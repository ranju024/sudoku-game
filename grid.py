from random import sample
from selection import SelectNumber
from copy import deepcopy

SUB_GRID_SIZE = 3
GRID_SIZE = SUB_GRID_SIZE * SUB_GRID_SIZE

# Creates the x,y coordinates for drawing the grid lines.
def create_line_coordinates(cell_size: int) -> list[list[tuple]]:
    points = []
    
    for y in range(1, 9):
        # horizontal points
        temp = []
        temp.append((0, y * cell_size)) # x,y points (0,50), (0, 100), (0, 150), ..(0, 400)
        temp.append((cell_size * 9, y * cell_size)) # x,y points (450,50), (450, 100), (450, 150), ..(450, 400)

        points.append(temp)  # [[(0, 50), (450, 50)], [(0, 100), (450, 100)],...,[(450, 0), (450, 450)]]

    for x in range(1, 10):
        # vertical points
        temp = []
        temp.append((x * cell_size, 0))
        temp.append((x * cell_size, cell_size * 9))
        points.append(temp)
    print(points)
    return points

def pattern(row_num: int, col_num: int) -> int:
    """Generates a value for a cell based on row and column indices."""
    return (SUB_GRID_SIZE * (row_num % SUB_GRID_SIZE) + row_num // SUB_GRID_SIZE + col_num) % GRID_SIZE

def shuffle(samp: range) -> list:
    return sample(samp, len(samp))  # Eg: [0, 1, 2], [1, 2, 0], [ 2, 0, 1], ..

def create_grid(sub_grid: int) -> list[list]:
    ''' Creates the 9 x 9 grid filled with random numbers'''
    row_base = range(sub_grid)

    # Shuffle row/col sets to randomize subgrids and rows/cols within them
    rows = [g * sub_grid + r for g in shuffle(row_base) for r in shuffle(row_base)]
    cols = [g * sub_grid + c for g in shuffle(row_base) for c in shuffle(row_base)]

    nums = shuffle(range(1, sub_grid * sub_grid + 1))

    #  Fill the grid using the pattern function, 
    # mapped to the shuffled rows and columns.
    return [[nums[pattern(r, c)] for c in cols] for r in rows]

def remove_numbers(grid: list[list]) -> None:
    ''' Randomly sets numbers to 0 on the grid '''
    num_of_cells = GRID_SIZE * GRID_SIZE
    difficulty = 7  # 7 = Ideal, Lowest = 4; Lower the value, higher the difficulty
    empties = num_of_cells * 3 // difficulty
    for i in sample(range(num_of_cells), empties):  # Selects N = empties unique random numbers between 0 and 80
        grid[i // GRID_SIZE][i % GRID_SIZE] = 0

class Grid:
    def __init__(self, pygame, font):
        self.cell_size = 50
        self.num_x_offset = 17
        self.num_y_offset = 7
        self.line_coordinates = create_line_coordinates(self.cell_size)
        # print(f"cell size = {self.cell_size}")

        self.win = False
        self.game_font = font

        self.grid = create_grid(SUB_GRID_SIZE)
        self.__test_grid = deepcopy(self.grid)  # create a copy of self.grid before removing numbers
        print(f"test grid: {self.__test_grid}") 

        remove_numbers(self.grid)
        self.occupied_cell_coordinates = self.pre_occupied_cells()

        self.selection = SelectNumber(pygame, self.game_font)

    def restart(self) -> None:
        self.grid = create_grid(SUB_GRID_SIZE)
        self.__test_grid = deepcopy(self.grid)
        remove_numbers(self.grid)
        self.occupied_cell_coordinates = self.pre_occupied_cells()
        self.win = False

   
    def check_grids(self):
        ''' Checks if all the cells in the main grid and the test grid are equal. '''
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.grid[y][x] != self.__test_grid[y][x]:
                    return False
        return True


    def is_cell_preoccupied(self, x: int, y: int) -> bool:
        ''' Check for non-playable cells - preoccupied/initialized cells'''
        for cell in self.occupied_cell_coordinates:
            if x == cell[1] and y == cell[0]:  # x is column, y is row
                return True
        return False    
    

    def get_mouse_click(self, x: int, y: int) -> None:
        ''' Sets an empty cell to a selected number. '''
        if x <= self.cell_size * GRID_SIZE:  # x <= 450(50 * 9)
            # grid_x, grid_y = x // 50, y // 50
            grid_x, grid_y = x // self.cell_size, y // self.cell_size
            # print(grid_x, grid_y)
            if not self.is_cell_preoccupied(grid_x, grid_y):
                self.set_cell(grid_x,grid_y, self.selection.selected_number)

        self.selection.button_clicked(x, y)
        if self.check_grids():
            print("Won, Game Over!")
            self.win = True

        

    def pre_occupied_cells(self) -> list[tuple]:
        ''' Gather all (y, x) co-ordinates for all preoccupied/initialized cells. '''
        occupied_cell_coordinates = []
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.get_cell(x, y) != 0:
                    occupied_cell_coordinates.append((y, x))  # First the row, then the column: y, x
        return occupied_cell_coordinates

                                                        
    def __draw_lines(self, pg, surface) -> None:
        ''' Draw the grid lines '''
        for index, point in enumerate(self.line_coordinates):
            if index == 2 or index == 5 or index == 10 or index == 13:
                pg.draw.line(surface, (255, 255, 0), point[0], point[1]) # yellow lines on 3*3 box
            else:
                pg.draw.line(surface, (0, 50, 0), point[0], point[1])  # blue lines on each cell

    def __draw_numbers(self, surface) -> None:
        ''' Draw the grid numbers '''
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.get_cell(x, y) != 0:
                    if (y, x) in self.occupied_cell_coordinates:
                        text_surface = self.game_font.render(str(self.get_cell(x, y)), False, (0, 200, 255))
                    else:
                        text_surface = self.game_font.render(str(self.get_cell(x, y)), False, (0, 255, 0))

                    if self.get_cell(x, y) != self.__test_grid[y][x]:   # self.grid[y][x] != self.__test_grid[y][x]
                        text_surface = self.game_font.render(str(self.get_cell(x, y)), False, (255, 0, 0))

                    surface.blit(
                        text_surface, 
                        (x * self.cell_size + self.num_x_offset, y * self.cell_size + self.num_y_offset)
                    )

    def draw_all(self, pg, surface):
        self.__draw_lines(pg, surface)
        self.__draw_numbers(surface)
        self.selection.draw(pg, surface)

    def get_cell(self, x: int, y: int)-> int:
        ''' Get a cell value at (y, x) '''
        return self.grid[y][x]

    def set_cell(self, x: int, y: int, value: int)-> None:
        ''' Set a cell value at (y, x) '''
        self.grid[y][x] = value

    def show(self):
        ''' Print the grid row by row to the output'''
        for row in self.grid:
            print(row)

if __name__ == "__main__":
    grid = Grid()
    grid.show()



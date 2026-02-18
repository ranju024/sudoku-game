import pygame
import os # import the standard os module
from grid import Grid

'''
Set the desired window position (x, y)
Correct syntax for setting environment variable;
Set sudoku window 200 pixels to the right, 100 pixels down from top
SDL = Simple DirectMedia Layer
'''
x = 200
y = 100
os.environ['SDL_VIDEO_WINDOW_POS'] = f"{x}, {y}"
# os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (x, y)

pygame.display.set_caption('Sudoku') # Windows Caption
surface = pygame.display.set_mode((615, 450))  # Create window surface of size 615 x 450; each cell is 50 x 50

pygame.font.init()
game_font = pygame.font.SysFont(name= 'Comic Sans MS', size = 27)
game_font2 = pygame.font.SysFont(name= 'Comic Sans MS', size = 14)

grid = Grid(pygame, game_font)

# Required to keep the window open
running = True

while running:
    # check for input events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # Quit if user clicks on Close(X)
            running = False

        # check if the left mouse button is being held down at that moment.
        if event.type == pygame.MOUSEBUTTONDOWN and not grid.win:
            if pygame.mouse.get_pressed()[0]:  # Check for the left mouse button
                pos = pygame.mouse.get_pos()  # if yes, store the current mouse position in the variable pos.
                grid.get_mouse_click(pos[0], pos[1])

        # Detect key press
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and grid.win:
                print("Spacebar pressed!")
                grid.restart()


    surface.fill((0,0,0))  # fills the surface black

    # draw the grid and numbers
    grid.draw_all(pygame, surface)

    if grid.win:
        # Render the text: Surface, antialias, color
        won_surface = game_font.render("You Won!", False, (0, 255, 0))
        # Blit the text surface onto the screen
        surface.blit(won_surface, (475, 325))

        press_space_surf = game_font2.render(f"Press Space to Restart!!", False, (0, 215, 200))
        surface.blit(press_space_surf, (452, 365))


    # Update the entire display
    pygame.display.flip()  # update the window surface

    '''
    In Pygame, pygame.display.flip() is used to update the entire display surface to the screen.
    When you draw or blit images onto the screen surface in Pygame, 
    those changes happen in memory first (off-screen). 
    They are not visible until you explicitly update the display.

    How it works:
    => Double buffering: Pygame uses a back buffer (off-screen) and a front buffer (on-screen).
    => You draw everything to the back buffer.
    => pygame.display.flip() swaps the buffers — making the back buffer visible and the old front buffer the new back buffer.
    => This ensures smooth animations without flickering.
    '''

pygame.quit()
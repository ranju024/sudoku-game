class SelectNumber:
    def __init__(self, pygame, font):
        self.pygame = pygame
        self.btn_w = 43  # button width
        self.btn_h = 43  # button height
        self.my_font = font
        self.selected_number = 0

        self.color_selected = (0, 255, 0)  # green
        self.color_normal = (255, 255, 255) #white

        self.btn_positions = [
            (475, 25), (527, 25),
            (475, 77), (527, 77),
            (475, 129), (527, 129),
            (475, 181), (527, 181),
            (500, 233)
        ]

    def draw(self, pygame, surface):
        for index, pos in enumerate(self.btn_positions):
            pygame.draw.rect(surface, self.color_normal, [pos[0], pos[1], self.btn_w, self.btn_h], width=2, border_radius=5)

            # checking for mouse hover
            if self.button_hover(pos):
                pygame.draw.rect(surface, self.color_selected, [pos[0], pos[1], self.btn_w, self.btn_h], width=2, border_radius=5)
                text_surface = self.my_font.render(str(index+1), True, (0, 255, 0))
            else:
                text_surface = self.my_font.render(str(index+1), True, self.color_normal)  # False: A boolean for antialiasing (smoothing)

            # check if a number was selected, then draw it green
            if self.selected_number > 0:
                if self.selected_number - 1 == index:
                    pygame.draw.rect(surface, self.color_selected, [pos[0], pos[1], self.btn_w, self.btn_h], width=2, border_radius=5)
                    text_surface = self.my_font.render(str(index + 1), True, self.color_selected)


            surface.blit(text_surface, (pos[0] + 13, pos[1]))

    def button_clicked(self, mouse_x: int, mouse_y: int) -> None:
        for index, pos in enumerate(self.btn_positions):
            if self.on_button(mouse_x, mouse_y, pos):
                self.selected_number = index + 1

# here, pos => position of button

    def button_hover(self, pos: tuple) -> bool | None:
        mouse_pos = self.pygame.mouse.get_pos()
        if self.on_button(mouse_pos[0], mouse_pos[1], pos):
            return True

    def on_button(self, mouse_x: int, mouse_y: int, pos: tuple) -> bool:
        return (pos[0] < mouse_x < (pos[0] + self.btn_w)) \
                and \
                (pos[1] < mouse_y < (pos[1] + self.btn_h))
    
    

import pygame
from settings import WIDTH, HEIGHT


class TitleScreen:
    def __init__(self):


        self.title_image = pygame.image.load("Images/title_menu.jpg")
        self.title_image = pygame.transform.scale(self.title_image, (WIDTH, HEIGHT))

        # Step 1, initalise font by storing an instance of the class
        # in a vairable
        # Creating the project title
        self.title_font = pygame.font.Font(None, 48)
        # Step 2, 'render' a surface by storing a call of the render()
        # to a new variable
        # Generating and storing a render
        self.title_surface = self.title_font.render(
            "Incandescence in Kindling", True, "White"
        )
        # Step 3, Give it a position with a rectangle
        # giving it a rect
        self.title_rect = self.title_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 280)
        )                                     # Offset

        # Title card message to progress to menu
        self.title_message_font = pygame.font.Font(None, 40)
        self.title_message_surface = self.title_message_font.render(
            "Mouse click to continue", True, "white"
        )
        self.title_message_rect = self.title_message_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 )
        )

    def draw(self, screen):
        screen.blit(self.title_image, (0,0))
        screen.blit(self.title_surface, self.title_rect)
        screen.blit(self.title_message_surface, self.title_message_rect)

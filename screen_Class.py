import pygame
from settings import WIDTH, HEIGHT


class TitleScreen:
    def __init__(self):


        # The title screen image    
        self.title_screen_image = pygame.image.load("Images/title_menu.jpg")
        self.title_screen_image = pygame.transform.scale(self.title_screen_image, (WIDTH, HEIGHT))


       # Title screen message font
        self.title_font = pygame.font.Font(None, 48)
        # Generating and storing a render
        self.title_surface = self.title_font.render(
            "Incandescence in Kindling", True, "White"
        )
        # Generating a rect for the render
        self.title_rect = self.title_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 280)
        )                                     # Offset


        # Click to continue message
        self.continue_message_font = pygame.font.Font(None, 40)
        # Render sruface for click to continue
        self.continue_message_surface = self.continue_message_font.render(
            "Click to continue", True, "white"
        )
        # Rect for the surface
        self.title_message_rect = self.continue_message_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 )
        )


    # Drawing method
    def draw(self, screen):
        screen.blit(self.title_image, (0,0))
        screen.blit(self.title_surface, self.title_rect)
        screen.blit(self.title_message_surface, self.title_message_rect)

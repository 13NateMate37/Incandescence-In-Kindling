import pygame
from settings import HEIGHT, WIDTH


class MainMenuScreen:
    def __init__(self):
        # The main menu image
        self.main_menu_image = pygame.image.load("Images/main_menu.png").convert_alpha()
        self.main_menu_image = pygame.transform.scale(
            self.main_menu_image, (WIDTH, HEIGHT)
        )
        # Main mneu message font
        self.menu_text_font = pygame.font.SysFont("Harrington", 36)
        # Making the surfaces
        self.new_character_surface = self.menu_text_font.render(
            "New Character", True, "white"
        )
        self.continue_surface = self.menu_text_font.render(
            "Continue", True, "white"
        )
        # Making the rectangles
        self.new_character_rect = self.new_character_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 50)
        )  # Offset
        self.continue_rect = self.continue_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 + 10)
        )  # Offset

    # Drawing method
    def draw(self, screen):
        screen.blit(self.main_menu_image, (0, 0))
        screen.blit(self.new_character_surface, self.new_character_rect)
        screen.blit(self.continue_surface, self.continue_rect)

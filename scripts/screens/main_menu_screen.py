import pygame
from settings import HEIGHT, WIDTH, Colours


class MainMenuScreen:
    def __init__(self):

        self._setup_image()
        self._setup_fonts()
        self._setup_menu_buttons()
        

    def _setup_image(self):
        # The main menu image
        self.image = pygame.image.load("Images/main_menu.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (WIDTH, HEIGHT))


    def _setup_fonts(self):
        self.menu_text_font = pygame.font.SysFont("Harrington", 36)


    def _setup_menu_buttons(self):
        # Surface then Rectangle
        # Making the surfaces
        self.new_character_surface = self.menu_text_font.render(
        "New Character", True, Colours.WHITE)

        self.continue_surface = self.menu_text_font.render(
            "Continue", True, Colours.WHITE)
        
        # Making the rectangles
        self.new_character_rect = self.new_character_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 50))
          
        self.continue_rect = self.continue_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 + 10))  


        # the dynamic method, typed for practice
        # Advised via inbuilt copilot that this is,
        # It has the drawback of:
        # Hiding the attribute names behind setattr()
        # Requiring getattr() or fixed attribute names elsewhere
        # Being harder to find with IDE autocompletion
        # Saving very little code for only two items
        # Explicit setup is better when a menu has a fixed, small number of items:
        
        # menu_buttons = (
        #     ("new_character", "New Character", HEIGHT // 2 - 50),
        #     ("continue", "Continue", HEIGHT // 2 + 10),
        # )
         
        # for name, text, y_position in menu_buttons:
        #    surface = self.menu_text_font.render(text, True, Colours.WHITE) 
        #    rect = surface.get_rect(center= (WIDTH // 2,y_position))

        #    setattr(self, f"{name}_surf", surface)
        #    setattr(self, f"{name}_surf", rect)


    # Drawing method
    def draw(self, screen):
        screen.blit(self.image, (0, 0))
        screen.blit(self.new_character_surface, self.new_character_rect)
        screen.blit(self.continue_surface, self.continue_rect)

import pygame
from settings import WIDTH, HEIGHT, Colours


class TitleScreen:
    def __init__(self):
        # The title screen image    
        self.image = pygame.image.load("Images/title_menu.png")
        self.image = pygame.transform.scale(self.image, (WIDTH, HEIGHT))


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
        self.continue_message_rect = self.continue_message_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 )
        )


    # Drawing method
    def draw(self, screen):
        screen.blit(self.image, (0,0))
        screen.blit(self.title_surface, self.title_rect)
        screen.blit(self.continue_message_surface, self.continue_message_rect)




class MainMenuScreen:
    def __init__(self):
        # The main menu image
        self.main_menu_image = pygame.image.load("Images/main_menu.png")
        self.main_menu_image = pygame.transform.scale(self.main_menu_image, (WIDTH, HEIGHT))
        # Main mneu message font 
        self.menu_text_font = pygame.font.Font(None, 36)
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
        )                                    # Offset
        self.continue_rect = self.continue_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 + 10)
        )                                    # Offset

    
    # Drawing method
    def draw(self, screen):
        screen.blit(self.main_menu_image, (0,0))
        screen.blit(self.new_character_surface, self.new_character_rect)
        screen.blit(self.continue_surface, self.continue_rect)




class Character_Creation_Screen:
    def __init__(self):
        
        
        # Background image
        self.image = pygame.image.load("Images/char_creation_menu.png")
        self.image = pygame.transform.scale(self.image, (WIDTH,HEIGHT))


        # Left most panel
        # Storing the panels width and height in pixels
        self.panel1_width = 300 
        self.panel1_height = 680


        # Finds the left edge and centers it horizontally/vertically 
        self.panel1_x = 20
        self.panel1_y = (HEIGHT - self.panel1_height) // 2
        # Making it all 1 object that can be interacted width
        self.panel1_rect = pygame.Rect(
            self.panel1_x, self.panel1_y, self.panel1_width, self.panel1_height
        )

        # Making a surface for detection
        self.panel1_surf = pygame.Surface(
            (self.panel1_width, self.panel1_height), pygame.SRCALPHA
        )
        # Colouring
        self.panel1_surf.fill(Colours.TRANSLUCENT_BLACK)



    # Drawing it
    def draw(self, screen):
        screen.blit(self.image, (0,0))
        screen.blit(self.panel1_surf, self.panel1_rect)
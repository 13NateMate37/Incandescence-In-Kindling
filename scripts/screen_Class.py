import pygame
from settings import WIDTH, HEIGHT, Colours


class TitleScreen:
    def __init__(self):
        # The title screen image    
        self.image = pygame.image.load("Images/title_menu.png")
        self.image = pygame.transform.scale(self.image, (WIDTH, HEIGHT))


       # Title screen message font
        self.title_font = pygame.font.SysFont("papyrus", 48)
        # Generating and storing a render
        self.title_surface = self.title_font.render(
            "Incandescence in Kindling", True, "White"
        )
        # Generating a rect for the render
        self.title_rect = self.title_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 280)
        )                                     # Offset


        # Click to continue message
        self.continue_message_font = pygame.font.SysFont("Harrington", 40)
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
        
         
        # CCG1 Background image
        self.image = pygame.image.load("Images/char_creation_menu.png")
        self.image = pygame.transform.scale(self.image, (WIDTH,HEIGHT))


        # Left most black panel overlay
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
        
        

        # Enter name section
        # Initialising the empty string
        self.character_name = ""
        # State tracker?
        self.name_field_active = False
        # Setting up font
        self.name_font = pygame.font.SysFont("Book Antiqua", 24)
        # Rendering text
        self.enter_name = self.name_font.render(
            "Enter Character Name:", True, Colours.PARCHMENT
        )
        # Making it's rectangle
        self.enter_name_rect = self.enter_name.get_rect(
            # Markking the top left's x and y  
            topleft=(self.panel1_x + 15, self.panel1_y + 8)
        )
        self.input_window_rect = pygame.Rect(
            self.panel1_x +7,
            self.panel1_y + 40 ,
            self.panel1_width - 14,
            30
        )
        
        
        
        # Center black panel overlay
        # Storing the panels width and height in pixels
        self.panel2_width = 500 
        self.panel2_height = 680


        # Finds the left edge and centers it horizontally/vertically 
        self.panel2_x = 341
        self.panel2_y = (HEIGHT - self.panel1_height) // 2
        # Making it all 1 object that can be interacted width
        self.panel2_rect = pygame.Rect(
            self.panel2_x, self.panel2_y, self.panel2_width, self.panel2_height
        )

        # Making a surface for detection
        self.panel2_surf = pygame.Surface(
            (self.panel2_width, self.panel2_height), pygame.SRCALPHA
        )
        # Colouring
        self.panel2_surf.fill(Colours.TRANSLUCENT_BLACK)




    def handle_mouseclick(self, position):
        self.name_field_active = self.input_window_rect.collidepoint(position)


    # Take keyboard input
    def take_input(self, event):
        # If attribute is False
        if not self.name_field_active:
            # Do nothing
            return
        # If event is backspace
        if event.key == pygame.K_BACKSPACE:
            # Remove the last index of the list
            self.character_name = self.character_name[:-1]
        # If the event is any unicode printable character
        elif event.unicode.isprintable() and len(self.character_name) < 25:
            # Append that character to the list attribute
            self.character_name += event.unicode


    # Drawing it
    def draw(self, screen):
        
        
        # Background image
        screen.blit(self.image, (0,0))
        
        
        # Left most panel
        screen.blit(self.panel1_surf, self.panel1_rect)
        
        # Enter name field
        screen.blit(self.enter_name, self.enter_name_rect)
        field_colour = Colours.WHITE if self.name_field_active else Colours.PARCHMENT
        pygame.draw.rect(screen, field_colour, self.input_window_rect, border_radius=8)
        name_surface = self.name_font.render(self.character_name, True, Colours.BLACK)
        # Calculating the Y to veritically center it
        enter_name_y = self.input_window_rect.y + (self.input_window_rect.height - name_surface.get_height()) // 2
        screen.blit(name_surface, (self.enter_name_rect.x, enter_name_y))


        # Center panel
        screen.blit(self.panel2_surf, self.panel2_rect)




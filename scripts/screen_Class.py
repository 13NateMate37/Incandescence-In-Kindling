import pygame
from settings import WIDTH, HEIGHT, Colours


class TitleScreen:
    def __init__(self):
        # The title screen image    
        self.image = pygame.image.load("Images/title_menu.png").convert_alpha()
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
        self.main_menu_image = pygame.image.load("Images/main_menu.png").convert_alpha()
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
        
         
        # Character-creation background
        self.image = pygame.image.load("Images/char_creation_menu.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (WIDTH,HEIGHT))


        # Left panel overlay
        self.panel1_width = 300 
        self.panel1_height = 680
        self.panel1_rect = pygame.Rect(
            20,
            (HEIGHT - self.panel1_height) // 2,
            self.panel1_width,
            self.panel1_height,
        )
        self.panel1_surf = pygame.Surface(self.panel1_rect.size, pygame.SRCALPHA)
        self.panel1_surf.fill(Colours.TRANSLUCENT_BLACK)
        
        

        # Name entry
        self.character_name = ""
        self.name_field_active = False
        self.name_font = pygame.font.SysFont("Book Antiqua", 24)
        self.enter_name = self.name_font.render(
            "Enter Character Name:", True, Colours.PARCHMENT
        )
        self.enter_name_rect = self.enter_name.get_rect(
            topleft=(self.panel1_rect.x + 15, self.panel1_rect.y + 8)
        )
        self.input_window_rect = pygame.Rect(
            self.panel1_rect.x + 7,
            self.panel1_rect.y + 40,
            self.panel1_rect.width - 14,
            30,
        )
        
        
        
        # Center panel overlay
        self.panel2_width = 500 
        self.panel2_height = 680
        self.panel2_rect = pygame.Rect(
            self.panel1_rect.right + 21,
            (HEIGHT - self.panel2_height) // 2,
            self.panel2_width,
            self.panel2_height,
        )
        self.panel2_surf = pygame.Surface(self.panel2_rect.size, pygame.SRCALPHA)
        self.panel2_surf.fill(Colours.TRANSLUCENT_BLACK)


        # Right most panel Character sheet overlay
        # Set the width and height,
        # I have realised i could just be puttting these values
        # straight into  .Rect() but i've currently learned that way,
        # plus the one point of the namesd variables is clearer, and i've rather words 
        # than numbers
        self.panel3_width = 398
        self.panel3_height = 680
        
        
        # Make a rectangle for the Surface to read
        self.panel3_rect = pygame.Rect(
            self.panel2_rect.right + 21,
            (HEIGHT - self.panel3_height) // 2,
            self.panel3_width,
            self.panel3_height
        )
        # Making a Surafce object
        self.panel3_surf = pygame.Surface(
            # Giving the surf the same dimensions as the rect
            self.panel3_rect.size, 
            # Supporting per pixal transparency
            pygame.SRCALPHA)

        
        # Recommened this draw method as aposed to the same above because 
        # i wanted rounded corners
        pygame.draw.rect(
            # Takes a surface first
            self.panel3_surf,
            # Then a colour
            Colours.PARCHMENT,
            # Then a rect
            self.panel3_surf.get_rect(),
            # Specifying boarder radius
            border_radius = 12
        )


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




        # Right panel
        screen.blit(self.panel3_surf, self.panel3_rect)

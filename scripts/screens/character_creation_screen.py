import pygame
from settings import HEIGHT, WIDTH, Colours


class Character_Creation_Screen:
    def __init__(self):
        # Character-creation background
        self.image = pygame.image.load("Images/char_creation_menu.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (WIDTH, HEIGHT))


        # Making surface for the UI panels fade in
        self.panel0_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.panel0_surf_state = "hidden"
        self.fade_length = 300
        self.fade_start_time = None


        # Left panel overlay
        self.panel1_width = 300
        self.panel1_height = 640
        
        self.panel1_rect = pygame.Rect(
            5, # rects topleft x
            (HEIGHT - 680) // 2, # rects lefttop y. ITs equal to 20
            self.panel1_width,
            self.panel1_height,
        )
        self.panel1_surf = pygame.Surface(self.panel1_rect.size, pygame.SRCALPHA)
        self.panel1_surf.fill(Colours.TRANSLUCENT_BLACK)


        # Name entry

        # Blank Character name
        self.character_name = ""
        # Toggle for controlling keyboard input to it 
        self.name_field_active = False
        # Setting a font object  
        self.header_font = pygame.font.SysFont("Book Antiqua", 24)
        # renders the text using the font and taking 
        # the text, anti alias'd and the texts colour as values
        self.enter_name_prompt = self.header_font.render(
            "Enter Character Name:", True, Colours.PARCHMENT
        )
        # Setting the input windows dimensions and position
        self.enter_name_prompt_rect = self.enter_name_prompt.get_rect(
            topleft=(self.panel1_rect.x + 15, self.panel1_rect.y + 8)
        )
        # Setting the size of the input window rect
        self.input_window_rect = pygame.Rect(
            self.panel1_rect.x + 7,
            self.panel1_rect.y + 40,
            self.panel1_rect.width - 14,
            30,
        )


        # Return to menu button 
        self.return_button_rect = pygame.Rect(
            self.panel1_rect.x, # X coordinate for top left conrer
            self.panel1_rect.bottom + 5, # Y coordinate for top left corner
            self.panel1_rect.width, # Its width
            35 # It's height
        ) 
        # Making it's surface
        self.return_button_surf = pygame.Surface(
            self.return_button_rect.size,
            pygame.SRCALPHA
            )
        # Alter the rects shape
        pygame.draw.rect(
            self.return_button_surf, # Target surface
            Colours.TRANSLUCENT_BLACK, # Colour
            self.return_button_surf.get_rect(), # Target Rect
            border_radius=8 # Rounds the edges 
        )
        # The buttons text
        # Store a font object in an attribute
        self.ui_font = pygame.font.SysFont("Harrington", 20)
        # Rendering text using the font object 
        self.return_text = self.ui_font.render(
            "Return to menu", True, Colours.WHITE
        )
        # Making the renders rect
        self.return_text_rect = self.return_text.get_rect(
            # It's center is equal to the buttons' surfaces' rects' center
            center=self.return_button_surf.get_rect().center
        )



        # Center panel overlay
        self.panel2_width = 500
        self.panel2_height = 680
        self.panel2_rect = pygame.Rect(
            self.panel1_rect.right + 10,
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
        self.panel3_width = 445
        self.panel3_height = 680

        # Make a rectangle for the Surface to read
        self.panel3_rect = pygame.Rect(
            self.panel2_rect.right + 10,
            (HEIGHT - self.panel3_height) // 2,
            self.panel3_width,
            self.panel3_height,
        )
        # Making a Surafce object
        self.panel3_surf = pygame.Surface(
            # Giving the surf the same dimensions as the rect
            self.panel3_rect.size,
            # Supporting per pixal transparency
            pygame.SRCALPHA,
        )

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
            border_radius=12,
        )

        self.char_lvl = 1
        self.char_race = ""
        self.char_class_name = ""

    def start_panel0_fade(self):
        self.panel0_surf_state = "fading"
        self.fade_start_time = pygame.time.get_ticks()

    def reset_panel0_fade(self):
        self.panel0_surf_state = "hidden"
        self.fade_start_time = None

    # Process the fade
    def get_fade_alpha(self):
        # Gives a 0 to keep the opacity value 0
        if self.fade_start_time is None:
            return 0
        # A calculation of the captured time - the start time
        # Getting the current time in milliseconds,
        # Subtracting the recorded start time gives how long,
        # the fade has been running.
        elapsed_time = pygame.time.get_ticks() - self.fade_start_time
        # The above value is divided by 300 ran through min
        # Getting a moving value each frame the method is called
        progress = min(elapsed_time / self.fade_length, 1)
        # progress is translated to an opacity readable value and returned
        return int(progress * 255)



    def handle_mouseclick(self, position):
        self.name_field_active = self.input_window_rect.collidepoint(position)

        # Returns true or false if the click was on the return buttons rectangle
        return self.return_button_rect.collidepoint(position)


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
        elif event.unicode.isprintable() and len(self.character_name) < 20:
            # Append that character to the list attribute
            self.character_name += event.unicode

    # Drawing it
    def draw(self, screen):
        # Pre fading panel0
        self.panel0_surf.fill((0, 0, 0, 0))
        # Background image
        screen.blit(self.image, (0, 0))

        
        # Left most panel

        # Bliting the left panel to panel0
        self.panel0_surf.blit(self.panel1_surf, self.panel1_rect)


        # Enter name field

        # Places the "Enter Character Name" on panel0, using ↓ for positioning
        self.panel0_surf.blit(self.enter_name_prompt, self.enter_name_prompt_rect)
        # Making the entry fields colour
        entry_field_colour = (
            Colours.WHITE if self.name_field_active else Colours.PARCHMENT
        )
        # Drawing the entry field onto the panel0's surface, using the above set colour
        # using the input window rectangle, curving the boarder
        pygame.draw.rect(
            self.panel0_surf,
            entry_field_colour,
            self.input_window_rect,
            border_radius=8,
        )
        # Printing the entered text in the entry field
        render_name = self.header_font.render(self.character_name, True, Colours.BLACK)
        # Calculating the Y to veritically center it
        enter_name_prompt_y = self.input_window_rect.y + (
            self.input_window_rect.height - render_name.get_height()
        ) // 2
        # Bliting it all to panel0
        self.panel0_surf.blit(
            render_name, (self.enter_name_prompt_rect.x, enter_name_prompt_y)
        )
        
        # Bliting the return button
        self.return_button_surf.blit(self.return_text, self.return_text_rect)
        self.panel0_surf.blit(self.return_button_surf, self.return_button_rect)

        # Center panel
        # bliting to panel0
        self.panel0_surf.blit(self.panel2_surf, self.panel2_rect)

        # Right panel
        # Bliting to panel 0
        self.panel0_surf.blit(self.panel3_surf, self.panel3_rect)
        self.panel0_surf.blit(
            render_name,
            (self.panel3_rect.x + 10, self.panel3_rect.y + 10),
        )

        self.panel0_surf.set_alpha(self.get_fade_alpha())
        screen.blit(self.panel0_surf, (0, 0))

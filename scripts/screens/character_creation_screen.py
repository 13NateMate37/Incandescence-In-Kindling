import pygame
from scripts.character_Parent import Character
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


        # Creating a new character object
        self.NEW_CHARACTER = Character()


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
        self.header_font = pygame.font.SysFont("High Tower Text", 24)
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

        # Recommended this draw method as aposed to the same above because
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


        # Character sheet
        
        self.race = ""
        self.class_name = ""
        
        # Setting a font object for the headers
        self.sheet_headerfont =  pygame.font.SysFont("Harrington", 14)
        self.sheet_infofont = pygame.font.SysFont("High Tower Text", 18)

        # Headers for first section - Initial character information
        self.name_header = self.sheet_headerfont.render("Character Name:", True, Colours.BLACK)
        # Making the rect for the header, and setting it's position
        self.name_header_rect = self.name_header.get_rect(
            topleft=(self.panel3_rect.x + 10, self.panel3_rect.y + 10))
        # Making a surface for the header, using the rects size and supporting per pixel transparency
        self.name_header_surf = pygame.Surface(self.name_header_rect.size, pygame.SRCALPHA)
       
        # Level header components
        self.lvl_header = self.sheet_headerfont.render("Level:", True, Colours.BLACK)
        self.lvl_header_rect = self.lvl_header.get_rect(
            topleft=(self.name_header_rect.x, self.name_header_rect.y + 40))
        self.lvl_header_surf = pygame.Surface(self.lvl_header_rect.size, pygame.SRCALPHA)
        
        self.lvl = self.sheet_infofont.render(f"{self.NEW_CHARACTER.level}", True, Colours.BLACK) 
       
        # XP header components
        self.xp_header = self.sheet_headerfont.render("XP:", True, Colours.BLACK)
        self.xp_header_rect = self.xp_header.get_rect(
            topleft=(self.lvl_header_rect.x + 50, self.lvl_header_rect.y))
        self.xp_header_surf = pygame.Surface(self.xp_header_rect.size, pygame.SRCALPHA)

        self.xpfieldtest = self.sheet_infofont.render("3,600,000", True, Colours.BLACK)  
        self.xpfieldtest_rect = self.xpfieldtest.get_rect(
            topleft=(self.xp_header_rect.x + 30, self.xp_header_rect.y))
        self.xpfieldtest_surf = pygame.Surface(self.xpfieldtest_rect.size, pygame.SRCALPHA)
                 
        # Race header components
        self.race_header = self.sheet_headerfont.render("Race:", True, Colours.BLACK)
        self.race_header_rect = self.race_header.get_rect(
            topleft=(self.name_header_rect.x + 200, self.name_header_rect.y))
        self.race_header_surf = pygame.Surface(self.race_header_rect.size, pygame.SRCALPHA)
        
        # Class header components
        self.class_header = self.sheet_headerfont.render("Class:", True, Colours.BLACK)
        self.class_header_rect = self.class_header.get_rect(
            topleft=(self.race_header_rect.x + 95, self.race_header_rect.y))
        self.class_header_surf = pygame.Surface(self.class_header_rect.size, pygame.SRCALPHA)
               
        # Size header components
        self.size_header = self.sheet_headerfont.render("Size:", True, Colours.BLACK)
        self.size_header_rect = self.size_header.get_rect(
            topleft=(self.class_header_rect.x + 95, self.class_header_rect.y))
        self.size_header_surf = pygame.Surface(self.size_header_rect.size, pygame.SRCALPHA)
        
        # Deity header components
        self.deity_header = self.sheet_headerfont.render("Deity:", True, Colours.BLACK)
        self.deity_header_rect = self.deity_header.get_rect(
            topleft=(self.race_header_rect.x, self.race_header_rect.y + 40))
        self.deity_header_surf = pygame.Surface(self.deity_header_rect.size, pygame.SRCALPHA)
        
        # Alignment header components
        self.alignment_header = self.sheet_headerfont.render("Alignment:", True, Colours.BLACK)
        self.alignment_header_rect = self.alignment_header.get_rect(
            topleft=(self.class_header_rect.x + 10, self.class_header_rect.y + 40))
        self.alignment_header_surf = pygame.Surface(self.alignment_header_rect.size, pygame.SRCALPHA)


        # Headers for second section - Ability scores

        # Str
        self.str_header = self.sheet_headerfont.render("STR:", True, Colours.BLACK)
        self.str_header_rect = self.str_header.get_rect(
            topleft=(self.panel3_rect.x + 10, self.class_header_rect.y + 200))
        self.str_header_surf = pygame.Surface(self.str_header_rect.size, pygame.SRCALPHA)

        # Dex
        self.dex_header = self.sheet_headerfont.render("DEX:", True, Colours.BLACK)
        self.dex_header_rect = self.dex_header.get_rect(
            topleft=(self.panel3_rect.x + 10, self.class_header_rect.y + 200))
        self.dex_header_surf = pygame.Surface(self.dex_header_rect.size, pygame.SRCALPHA)
 
        # Con
        self.con_header = self.sheet_headerfont.render("CON:", True, Colours.BLACK)
        self.con_header_rect = self.con_header.get_rect(
            topleft=(self.panel3_rect.x + 10, self.class_header_rect.y + 200))
        self.con_header_surf = pygame.Surface(self.con_header_rect.size, pygame.SRCALPHA)

        # Int
        self.int_header = self.sheet_headerfont.render("INT:", True, Colours.BLACK)
        self.int_header_rect = self.int_header.get_rect(
            topleft=(self.panel3_rect.x + 10, self.class_header_rect.y + 200))
        self.int_header_surf = pygame.Surface(self.int_header_rect.size, pygame.SRCALPHA)

        # Wis
        self.wis_header = self.sheet_headerfont.render("WIS:", True, Colours.BLACK)
        self.wis_header_rect = self.wis_header.get_rect(
            topleft=(self.panel3_rect.x + 10, self.class_header_rect.y + 200))
        self.wis_header_surf = pygame.Surface(self.wis_header_rect.size, pygame.SRCALPHA)

        # Chr
        self.cha_header = self.sheet_headerfont.render("CHA:", True, Colours.BLACK)
        self.cha_header_rect = self.cha_header.get_rect(
            topleft=(self.panel3_rect.x + 10, self.class_header_rect.y + 200))
        self.cha_header_surf = pygame.Surface(self.cha_header_rect.size, pygame.SRCALPHA)

        
        
        # Headers for third section - Primary stats 
        self.hp_header = self.sheet_headerfont.render("HP:", True, Colours.BLACK)
        self.ac_header = self.sheet_headerfont.render("AC:", True, Colours.BLACK)
        # Touch AC and Flat Footed AC
        self.tac_header = self.sheet_headerfont.render("T-AC:", True, Colours.BLACK)
        self.ffac_header = self.sheet_headerfont.render("FF-AC:", True, Colours.BLACK)
        self.move_speed_header = self.sheet_headerfont.render("Move Speed:", True, Colours.BLACK)
        self.initiative_header = self.sheet_headerfont.render("Initiative:", True, Colours.BLACK)

        # Headers for fourth section - Combat & Defenses
        # Saves
        self.fort_save_header = self.sheet_headerfont.render("Fort Save:", True, Colours.BLACK)
        self.ref_save_header = self.sheet_headerfont.render("Rflx Save:", True, Colours.BLACK)
        self.will_save_header = self.sheet_headerfont.render("Will Save:", True, Colours.BLACK)
        self.spell_resist_header = self.sheet_headerfont.render("Magic Resist:", True, Colours.BLACK)
        # Combat
        self.base_atk_bonus_header = self.sheet_headerfont.render("BAB:", True, Colours.BLACK)
        # Combat Maneuver Bonus / Defence
        self.cmb_header = self.sheet_headerfont.render("CMB:", True, Colours.BLACK)
        self.cmd_header = self.sheet_headerfont.render("CMD:", True, Colours.BLACK)


     




    # Turns on the fade trigger variable and records the time the fade started
    def start_panel0_fade(self):
        self.panel0_surf_state = "fading"
        self.fade_start_time = pygame.time.get_ticks()


    # Resets the fade trigger variable and the start time variable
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
        name_on_sheet = self.sheet_infofont.render(self.character_name, True, Colours.BLACK)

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

        # Bliting the right panel to panel0
        self.panel0_surf.blit(self.panel3_surf, self.panel3_rect)

        # Headers
        
        # Name header
        self.panel0_surf.blit(self.name_header, self.name_header_rect)
        # Level header
        self.panel0_surf.blit(self.lvl_header, self.lvl_header_rect)
        # XP header
        self.panel0_surf.blit(self.xp_header, self.xp_header_rect)
        # Race header
        self.panel0_surf.blit(self.race_header, self.race_header_rect)
        # Class header
        self.panel0_surf.blit(self.class_header, self.class_header_rect)
        # Alignment header
        self.panel0_surf.blit(self.alignment_header, self.alignment_header_rect)
        # Deity header
        self.panel0_surf.blit(self.deity_header, self.deity_header_rect)
        # Size header
        self.panel0_surf.blit(self.size_header, self.size_header_rect)
        


        # Bliting character name to panel0
        self.panel0_surf.blit(
            name_on_sheet,
            (self.name_header_rect.x , self.name_header_rect.y + 20),
        )

        # Race entry space test
        self.panel0_surf.blit(
            name_on_sheet,
            (self.race_header_rect.x , self.race_header_rect.y + 20),
            # (self.name_header_rect.x , self.name_header_rect.y + 20),

        )
        # Class entry space test
        self.panel0_surf.blit(
            name_on_sheet,
            (self.class_header_rect.x , self.class_header_rect.y + 20),
            # (self.name_header_rect.x , self.name_header_rect.y + 20),

        )
        # Size entry space test
        self.panel0_surf.blit(
            name_on_sheet,
            (self.size_header_rect.x + 10 , self.size_header_rect.y + 20),
            # (self.name_header_rect.x , self.name_header_rect.y + 20),
        )

        # Deity entry space test
        self.panel0_surf.blit(
            name_on_sheet,
            (self.deity_header_rect.x , self.deity_header_rect.y + 20),
            # (self.name_header_rect.x , self.name_header_rect.y + 20),
        )

        # Alignment entry space test
        self.panel0_surf.blit(
            name_on_sheet,
            (self.alignment_header_rect.x , self.alignment_header_rect.y + 20),
            # (self.name_header_rect.x , self.name_header_rect.y + 20),
        )



        
        # Bliting the level to panel0
        self.panel0_surf.blit(
            self.lvl,
            (self.lvl_header_rect.x + 36, self.lvl_header_rect.y)
        )
        # Bliting the XP to panel0
        self.panel0_surf.blit(
            self.xpfieldtest,
            (self.xpfieldtest_rect.x, self.xpfieldtest_rect.y)
        )

        
        self.panel0_surf.set_alpha(self.get_fade_alpha())
        screen.blit(self.panel0_surf, (0, 0))

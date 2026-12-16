import pygame

from scripts.character_sheet import Character
from settings import Colours, HEIGHT, WIDTH


class Character_Creation_Screen:
    def __init__(self):
        # Load static images once instead of repeatedly inside draw().
        self.image = pygame.image.load("Images/char_creation_menu.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (WIDTH, HEIGHT))

        # trans_panel collects the interface and receives the fade alpha.
        # SRCALPHA allows it to store partial transparency for fading.
        self.trans_panel_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.trans_panel_surf_state = "hidden"
        self.fade_length = 300
        self.fade_start_time = None

        self.NEW_CHARACTER = Character()
        self.character_name = ""
        self.name_field_active = False
        self.race = ""
        self.class_name = ""
        self.character_level = 1

        # __init__ describes the setup order; implementation is divided below.
        # This is "separation of concerns": construction is organized by
        # responsibility, while each helper owns only the work for that area.
        self._setup_fonts()
        self._setup_panels()
        self._setup_name_entry_button()
        self._setup_stat_generation_buttons()
        self._setup_PickYourRace_button()
        self._setup_ChooseAClass_button()
        self._setup_SpendSP_button()
        self._setup_StartingFeats_button()
        self._setup_PersonalityNTraits_button()
        self._setup_SelectSpells_button()
        self._setup_return_button()
        self._setup_character_sheet()

        # 'Is the field for the player to enter their character name' open
        self.name_entry_open = False
        # Attribute to store a millisecond value for animating 
        self.name_entry_progress = 0.0
        # Snapshot the last tiome time stamp
        self.last_ms_stamp_name_entry = pygame.time.get_ticks()

        # Stat Generation sub buttons

        # Initalise closed
        self.statGen_open = False


 
    def _setup_fonts(self):
        # Fonts are shared resources: multiple labels reuse these objects.
        self.header_font = pygame.font.SysFont("High Tower Text", 24)
        self.ui_font = pygame.font.SysFont("Harrington", 20)
        self.sheet_headerfont = pygame.font.SysFont("Harrington", 14)
        self.sheet_infofont = pygame.font.SysFont("High Tower Text", 18)




    def _setup_panels(self):
        # A Rect stores both dimensions and position for a panel.
        # Rect.right and Rect.bottom are also useful for placing nearby UI.
        self.left_panel_width = 300
        self.left_panel_height = 640
        self.left_panel_rect = pygame.Rect(
            5,
            (HEIGHT - 680) // 2,
            self.left_panel_width,
            self.left_panel_height,
        )
        self.left_panel_surf = pygame.Surface(self.left_panel_rect.size, pygame.SRCALPHA)
        self.left_panel_surf.fill(Colours.TRANSLUCENT_BLACK)

        self.center_panel_width = 500
        self.center_panel_height = 680
        self.center_panel_rect = pygame.Rect(
            self.left_panel_rect.right + 10,
            (HEIGHT - self.center_panel_height) // 2,
            self.center_panel_width,
            self.center_panel_height,
        )
        self.center_panel_surf = pygame.Surface(self.center_panel_rect.size, pygame.SRCALPHA)
        self.center_panel_surf.fill(Colours.TRANSLUCENT_BLACK)

        self.sheet_panel_width = 445
        self.sheet_panel_height = 680
        self.sheet_panel_rect = pygame.Rect(
            self.center_panel_rect.right + 10,
            (HEIGHT - self.sheet_panel_height) // 2,
            self.sheet_panel_width,
            self.sheet_panel_height,
        )
        self.sheet_panel_surf = pygame.Surface(
            self.sheet_panel_rect.size,
            pygame.SRCALPHA,
        )
        pygame.draw.rect(
            self.sheet_panel_surf,
            Colours.PARCHMENT,
            self.sheet_panel_surf.get_rect(),
            border_radius=12,
        )




    def _setup_name_entry_button(self):
        # Static prompt setup; the player's changing text is rendered in draw().
        # Creating a render object with inserted values
        self.ui_txt_EntCharName = self.header_font.render(
            "Enter Character Name",
            True,
            Colours.BLACK,
        )

        # Making the buttons areas
        self.ui_btn_EntCharName_rect = pygame.Rect(
            self.left_panel_rect.x + 7,
            self.left_panel_rect.y + 8,
            self.left_panel_rect.width - 14,
            35,
        )
        
        # Marking the text position
        self.ui_txt_EntCharName_rect = self.ui_txt_EntCharName.get_rect(
            center=self.ui_btn_EntCharName_rect.center)

        
        # Marking a rect for the inut window
        self.name_inputF_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x,
            self.ui_btn_EntCharName_rect.bottom + 8,
            self.ui_btn_EntCharName_rect.width,
            self.ui_btn_EntCharName_rect.height)




    def _setup_stat_generation_buttons(self):
        # First create the render
        # Attribute_name is equal to render()
        self.ui_txt_StatGen = self.header_font.render(
            "Stat Generation", True, Colours.BLACK)
        # Now make the button area, which is an Attribute_rect 
        # made with pygame.Rect, giving x, y, w, h 
        self.ui_btn_StatGen_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x, # Root as far left as 
            self.ui_btn_EntCharName_rect.bottom + 8, # Root as far down as  
            self.ui_btn_EntCharName_rect.width, # As wide as 
            self.ui_btn_EntCharName_rect.height) # As long as 
        # Giving the render object a rectangle
        # appending corrosponding render attribute with .get_rect()
        self.ui_txt_StatGen_rect = self.ui_txt_StatGen.get_rect(
            # Feeding a center value of the corrosponding btn rect
            center =  self.ui_btn_StatGen_rect.center)
            # Remember to call in init after 

        # Sub button 1 rendered surface 
        self.ui_txt_StdArray = self.header_font.render(
            "Standard Array", True, Colours.BLACK)
        # Sub button 1 rect
        self.ui_btn_StdArray_rect = pygame.Rect(
            self.ui_btn_StatGen_rect.x, # Root, as far left as 
            self.ui_btn_StatGen_rect.bottom + 8, # Root as far down as 
            310,
            35)
        self.ui_txt_StdArray_rect = self.ui_txt_StdArray.get_rect(
            center = self.ui_btn_StdArray_rect.center)
        

        # Sub button 2 rendered surface 
        self.ui_txt_PntBy = self.header_font.render(
            "Point Buy", True, Colours.BLACK)
        # Sub button 2 rect
        self.ui_btn_PntBy_rect = pygame.Rect(
            self.ui_btn_StdArray_rect.x + 4, # Root, as far left as 
            self.ui_btn_StdArray_rect.bottom + 8, # Root as far down as 
            310,
            35)
        self.ui_txt_PntBy_rect = self.ui_txt_PntBy.get_rect(
            center = self.ui_btn_PntBy_rect.center) 

        
        



        




    def _setup_PickYourRace_button(self):
        # First create the render
        # Attribute_name is equal to render()
        self.ui_txt_PkRace = self.header_font.render(
            "Pick Your Race", True, Colours.BLACK)
        # Now make the button area, which is an Attribute_rect 
        # made with pygame.Rect, giving x, y, w, h 
        self.ui_btn_PkRace_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x, # Root as far left as 
            self.ui_btn_StatGen_rect.bottom + 8, # Root as far down as  
            self.ui_btn_EntCharName_rect.width, # As wide as 
            self.ui_btn_EntCharName_rect.height) # As long as 
        # Giving the render object a rectangle
        # appending corrosponding render attribute with .get_rect()
        self.ui_txt_PkRace_rect = self.ui_txt_PkRace.get_rect(
            # Feeding a center value of the corrosponding btn rect
            center =  self.ui_btn_PkRace_rect.center)
            # Remember to call in init after 




    def _setup_ChooseAClass_button(self):
        # First create the render
        # Attribute_name is equal to render()
        self.ui_txt_ChsClss = self.header_font.render(
            "Choose A Class", True, Colours.BLACK)
        # Now make the button area, which is an Attribute_rect 
        # made with pygame.Rect, giving x, y, w, h 
        self.ui_btn_ChsClss_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x, # Root as far left as 
            self.ui_btn_PkRace_rect.bottom + 8, # Root as far down as  
            self.ui_btn_EntCharName_rect.width, # As wide as 
            self.ui_btn_EntCharName_rect.height) # As long as 
        # Giving the render object a rectangle
        # appending corrosponding render attribute with .get_rect()
        self.ui_txt_ChsClss_rect = self.ui_txt_ChsClss.get_rect(
            # Feeding a center value of the corrosponding btn rect
            center =  self.ui_btn_ChsClss_rect.center)
            # Remember to call in init after
            # You keep forgetting to call it in init mate
        



    def _setup_SpendSP_button(self):
        self.ui_txt_SpendSP = self.header_font.render(
            "Spend SP", True, Colours.BLACK)
        self.ui_btn_SpendSP_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x,
            self.ui_btn_ChsClss_rect.bottom + 8,
            self.ui_btn_EntCharName_rect.width,
            self.ui_btn_EntCharName_rect.height)
        self.ui_txt_SpendSP_rect = self.ui_txt_SpendSP.get_rect(
            center=self.ui_btn_SpendSP_rect.center)




    def _setup_StartingFeats_button(self):
        self.ui_txt_StartingFeats = self.header_font.render(
            "Starting Feats", True, Colours.BLACK)
        self.ui_btn_StartingFeats_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x,
            self.ui_btn_SpendSP_rect.bottom + 8,
            self.ui_btn_EntCharName_rect.width,
            self.ui_btn_EntCharName_rect.height)
        self.ui_txt_StartingFeats_rect = self.ui_txt_StartingFeats.get_rect(
            center=self.ui_btn_StartingFeats_rect.center)




    def _setup_PersonalityNTraits_button(self):
        self.ui_txt_PersonalityNTraits = self.header_font.render(
            "Personality & Traits", True, Colours.BLACK)
        self.ui_btn_PersonalityNTraits_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x,
            self.ui_btn_StartingFeats_rect.bottom + 8,
            self.ui_btn_EntCharName_rect.width,
            self.ui_btn_EntCharName_rect.height)
        self.ui_txt_PersonalityNTraits_rect = self.ui_txt_PersonalityNTraits.get_rect(
            center=self.ui_btn_PersonalityNTraits_rect.center)




    def _setup_SelectSpells_button(self):
        self.ui_txt_SelectSpells = self.header_font.render(
            "Select Spells", True, Colours.BLACK)
        self.ui_btn_SelectSpells_rect = pygame.Rect(
            self.ui_btn_EntCharName_rect.x,
            self.ui_btn_PersonalityNTraits_rect.bottom + 8,
            self.ui_btn_EntCharName_rect.width,
            self.ui_btn_EntCharName_rect.height)
        self.ui_txt_SelectSpells_rect = self.ui_txt_SelectSpells.get_rect(
            center=self.ui_btn_SelectSpells_rect.center)




    def _setup_return_button(self):
        # The button's Rect controls screen position; the text Rect controls
        # its position relative to the button surface.
        self.return_button_rect = pygame.Rect(
            self.left_panel_rect.x,
            self.left_panel_rect.bottom + 5,
            self.left_panel_rect.width,
            35,
        )
        self.return_button_surf = pygame.Surface(
            self.return_button_rect.size,
            pygame.SRCALPHA,
        )
        pygame.draw.rect(
            self.return_button_surf,
            Colours.TRANSLUCENT_BLACK,
            self.return_button_surf.get_rect(),
            border_radius=8,
        )
        self.return_text = self.ui_font.render(
            "Return to menu",
            True,
            Colours.WHITE,
        )
        self.return_text_rect = self.return_text.get_rect(
            center=self.return_button_surf.get_rect().center
        )

    def _make_sheet_header(self, name, text, topleft):
        # One call performs the repeated header operations.
        # surface is the rendered pixels, rect is its position and size,
        # and label_surf is the separate transparent Surface for this UI label.
        surface = self.sheet_headerfont.render(text, True, Colours.BLACK)
        rect = surface.get_rect(topleft=topleft)
        label_surf = pygame.Surface(rect.size, pygame.SRCALPHA)

        # setattr creates attributes from strings. For name="race", this creates
        # race_header, race_header_rect, and race_header_surf.
        # This is advanced/dynamic but less visible than explicit assignments.
        # Argements order, Object (The self), Name (As a str) and Values 
        # (Passing in the preconstructed variable)
        setattr(self, f"{name}_header", surface)
        setattr(self, f"{name}_header_rect", rect)
        setattr(self, f"{name}_header_surf", label_surf)

        # Return the Rect so later elements can place themselves relative to it.
        # Relative placement keeps the layout connected when panel coordinates
        # or text positions change.
        return rect

    def _setup_character_sheet(self):
        # Calls below choose unique text and positions; the helper creates the
        # matching Pygame objects without changing those layout choices.
        self.name_header_rect = self._make_sheet_header(
            "name",
            "Character Name:",
            (self.sheet_panel_rect.x + 10, self.sheet_panel_rect.y + 10),
        )

        self.lvl_header_rect = self._make_sheet_header(
            "lvl",
            "Level:",
            (self.name_header_rect.x, self.name_header_rect.y + 40),
        )
        self.lvl = self.sheet_infofont.render(
            f"{self.NEW_CHARACTER.level}",
            True,
            Colours.BLACK,
        )

        self.xp_header_rect = self._make_sheet_header(
            "xp",
            "XP:",
            (self.lvl_header_rect.x + 50, self.lvl_header_rect.y),
        )
        # self.xpfieldtest = self.sheet_infofont.render(
        #     "",
        #     True,
        #     Colours.BLACK,
        # )
        # self.xpfieldtest_rect = self.xpfieldtest.get_rect(
        #     topleft=(self.xp_header_rect.x + 30, self.xp_header_rect.y)
        # )
        # self.xpfieldtest_surf = pygame.Surface(
        #     self.xpfieldtest_rect.size,
        #     pygame.SRCALPHA,
        # )

        self.race_header_rect = self._make_sheet_header(
            "race",
            "Race:",
            (self.name_header_rect.x + 200, self.name_header_rect.y),
        )
        self.class_header_rect = self._make_sheet_header(
            "class",
            "Class:",
            (self.race_header_rect.x + 95, self.race_header_rect.y),
        )
        self.size_header_rect = self._make_sheet_header(
            "size",
            "Size:",
            (self.class_header_rect.x + 95, self.class_header_rect.y),
        )
        self.deity_header_rect = self._make_sheet_header(
            "deity",
            "Deity:",
            (self.race_header_rect.x, self.race_header_rect.y + 40),
        )
        self.alignment_header_rect = self._make_sheet_header(
            "alignment",
            "Alignment:",
            (self.class_header_rect.x + 10, self.class_header_rect.y + 40),
        )

        # The tuple supplies short names and text. Each item still receives an
        # explicitly calculated position in the loop.
        ability_y = self.class_header_rect.y + 90
        ability_score_pos = (
            ("str", "STR:", ability_y),
            ("dex", "DEX:", ability_y),
            ("con", "CON:", ability_y),
            ("int", "INT:", ability_y),
            ("wis", "WIS:", ability_y),
            ("cha", "CHA:", ability_y),
        )
        # Tuple unpacking separates one tuple into named variables. This line
        # turns ("str", "STR:", ability_y) into name, text, and y respectively.
        for index, (name, text, y) in enumerate(ability_score_pos):
            self._make_sheet_header(
                name,
                text,
                (self.sheet_panel_rect.x + 40 + index * 65, y),
            )

        # zip pairs names with labels by list position. "hp" receives "HP:",
        # "ac" receives "AC:", and so on.
        primary_stats = (
            "HP:",
            "AC:",
            "T-AC:",
            "FF-AC:",
            "Move Speed:",
            "Initiative:",
        )
        # zip() combines matching positions from two sequences. It returns pairs
        # such as ("hp", "HP:"), not one combined list of all data.
        for name, text in zip(
            ("hp", "ac", "tac", "ffac", "move_speed", "initiative"),
            primary_stats,
        ):
            setattr(
                self,
                f"{name}_header",
                self.sheet_headerfont.render(text, True, Colours.BLACK),
            )

        combat_headers = (
            ("fort_save", "Fort Save:"),
            ("ref_save", "Rflx Save:"),
            ("will_save", "Will Save:"),
            ("spell_resist", "Magic Resist:"),
            ("base_atk_bonus", "BAB:"),
            ("cmb", "CMB:"),
            ("cmd", "CMD:"),
        )
        for name, text in combat_headers:
            # These labels currently have only rendered text; Rect positioning
            # can be added later using the same pattern as the sheet headers.
            setattr(
                self,
                f"{name}_header",
                self.sheet_headerfont.render(text, True, Colours.BLACK),
            )

        cmb_header_rect = self._make_sheet_header(
            "cmb",
            "CMB:", 
            (self.sheet_panel_rect.x + 10, self.sheet_panel_rect.bottom -120))
        
        self._make_sheet_header(
            "cmd",
            "CMD:",
            (cmb_header_rect.right + 50, cmb_header_rect.y))




    def button_helper(self, surf, rect):

        # Makes the button body
        btn_body = pygame.draw.rect(
            surf, # Surface you're drawing too
            Colours.PARCHMENT, # Its colour
            rect, # position on screen
            border_radius=8)
        
     
                
        btn_bdr = pygame.draw.rect(
            surf, # Surface you're drawing too
            Colours.BROWN, # Its colour
            rect, # position on screen
            width=2, # Making it just an outline
            border_radius=8)
           
        return btn_body, btn_bdr




        
    def start_trans_panel_fade(self):
        # Change the fade state and record the first elapsed-time reference.
        self.trans_panel_surf_state = "fading"
        self.fade_start_time = pygame.time.get_ticks()



    def reset_trans_panel_fade(self):
        # Restoring hidden state makes get_fade_alpha() return transparent.
        self.trans_panel_surf_state = "hidden"
        self.fade_start_time = None



    def get_fade_alpha(self):
        # Convert elapsed milliseconds into a progress value from 0 to 1,
        # then scale that progress to Pygame's 0-255 alpha range.
        if self.fade_start_time is None:
            return 0

        elapsed_time = pygame.time.get_ticks() - self.fade_start_time
        # min() prevents progress and alpha from rising past their maximum.
        progress = min(elapsed_time / self.fade_length, 1)
        return int(progress * 255)


    def rect_animation(self, is_open, progress, prev_tstamp, start_y, end_y):
        # Snapshot the time
        current_tstamp = pygame.time.get_ticks()

        # Calc'ing the time between
        elapsed_ms = current_tstamp - prev_tstamp

        # Translating the elapsed_ms value into an incrementer
        step = elapsed_ms / 250 

        if is_open:
            # Capping the incrementer to 1 or 0 
            progress = min(1.0, progress + step)
        else:
            progress = max(0.0, progress - step)

        # How to calculate current position
        # using y because i want things to slide down or up
        # Where it is, is equal to the provided starting location,
        # plus the end location y - start location y, multiplied
        # by the progeress value, which is from 0 - 1                           
        current_y = start_y + (end_y - start_y) * progress

        return progress, current_tstamp, round(current_y)

      

    def handle_mouseclick(self, position):
        # If mouseclick was on the enter name rect,
        if self.ui_btn_EntCharName_rect.collidepoint(position):
            # value is swapped from T/F
            self.name_entry_open = not self.name_entry_open
            # value is set to False
            self.name_field_active = False
        # If mouseclick was on the rect and name entry open is true 
        elif self.name_entry_open and self.name_inputF_rect.collidepoint(position):
            # vlaue is set to True
            self.name_field_active = True
        else:
            # Keep both values false
            self.name_entry_open = False
            self.name_field_active= False
        
        return self.return_button_rect.collidepoint(position)
    

    

    def take_input(self, event):
        # Ignore all keyboard events unless the name field was clicked.
        if not self.name_field_active:
            return

        if event.key == pygame.K_BACKSPACE:
            self.character_name = self.character_name[:-1]
        elif event.unicode.isprintable() and len(self.character_name) < 20:
            self.character_name += event.unicode





    def draw(self, screen):
        """
        The following displays the background image, and surface used to control 
        ui transparency as a clear surface 
        """
        # Clear only the interface surface before rebuilding this frame.
        self.trans_panel_surf.fill((0, 0, 0, 0))
        screen.blit(self.image, (0, 0))


        """
        The following displays the left ui panel onto the trans panel 
        """
        # Bliting the first panel and enter name prompt
        self.trans_panel_surf.blit(self.left_panel_surf, self.left_panel_rect)



        """
        The following is for the Enter Character Name Button and it's components 
        """
        # Storing a condition for the colour in a variable
        inputF_colour = (Colours.WHITE if self.name_field_active else Colours.PARCHMENT)

        # Setting up the animation effect
        # Very likely getting refactored
        # 3 Varaibles are assigned the output values of rect_animation 
        new_progress, new_timestamp, animated_y = self.rect_animation(
            self.name_entry_open, # is_open
            self.name_entry_progress, # millisecond value 
            self.last_ms_stamp_name_entry, # last timestamp for it
            self.ui_btn_EntCharName_rect.y, # Where it starts
            self.name_inputF_rect.y) # Where its going

        # Giving name_entry_progress a new value
        self.name_entry_progress = new_progress
        # Giving it's last timestamp a new value 
        self.last_ms_stamp_name_entry = new_timestamp



        # Making a moving window for name input
        moving_name_inputF = self.name_inputF_rect.copy()
        moving_name_inputF.y = animated_y


        # Moving button for Stat Generation
        moving_ui_btn_StatGen_rect = self.ui_btn_StatGen_rect.copy()
        moving_ui_btn_StatGen_rect.y = moving_name_inputF.bottom + 8


        # Moving text for Stat Genereation
        moving_ui_txt_StatGen_rect = self.ui_txt_StatGen_rect.copy()
        moving_ui_txt_StatGen_rect.center = moving_ui_btn_StatGen_rect.center



        
        # Moving button for Picking Character Race
        moving_ui_btn_PkRace_rect = self.ui_btn_PkRace_rect.copy()
        moving_ui_btn_PkRace_rect.y = moving_ui_btn_StatGen_rect.bottom + 8


        # Moving text for Picking Character Race
        moving_ui_txt_PkRace_rect = self.ui_txt_PkRace_rect.copy()
        moving_ui_txt_PkRace_rect.center = moving_ui_btn_PkRace_rect.center

        
        # Moving button for Choose a Class
        moving_ui_btn_ChsClss_rect = self.ui_btn_ChsClss_rect.copy()
        moving_ui_btn_ChsClss_rect.y = moving_ui_btn_PkRace_rect.bottom + 8


        # Moving text for Choose a Class
        moving_ui_txt_ChsClss_rect = self.ui_txt_ChsClss_rect.copy()
        moving_ui_txt_ChsClss_rect.center = moving_ui_btn_ChsClss_rect.center


        # Moving button for Spend SP
        moving_ui_btn_SpendSP_rect = self.ui_btn_SpendSP_rect.copy()
        moving_ui_btn_SpendSP_rect.y = moving_ui_btn_ChsClss_rect.bottom + 8


        # Moving text for Spend SP
        moving_ui_txt_SpendSP_rect = self.ui_txt_SpendSP_rect.copy()
        moving_ui_txt_SpendSP_rect.center = moving_ui_btn_SpendSP_rect.center


        # Moving button for Starting Feats
        moving_ui_btn_StartingFeats_rect = self.ui_btn_StartingFeats_rect.copy()
        moving_ui_btn_StartingFeats_rect.y = moving_ui_btn_SpendSP_rect.bottom + 8


        # Moving text for Starting Feats
        moving_ui_txt_StartingFeats_rect = self.ui_txt_StartingFeats_rect.copy()
        moving_ui_txt_StartingFeats_rect.center = moving_ui_btn_StartingFeats_rect.center


        # Moving button for Personality and Traits
        moving_ui_btn_PersonalityNTraits_rect = self.ui_btn_PersonalityNTraits_rect.copy()
        moving_ui_btn_PersonalityNTraits_rect.y = moving_ui_btn_StartingFeats_rect.bottom + 8


        # Moving text for Personality and Traits
        moving_ui_txt_PersonalityNTraits_rect = self.ui_txt_PersonalityNTraits_rect.copy()
        moving_ui_txt_PersonalityNTraits_rect.center = moving_ui_btn_PersonalityNTraits_rect.center


        # Moving button for Select Spells
        moving_ui_btn_SelectSpells_rect = self.ui_btn_SelectSpells_rect.copy()
        moving_ui_btn_SelectSpells_rect.y = moving_ui_btn_PersonalityNTraits_rect.bottom + 8


        # Moving text for Select Spells
        moving_ui_txt_SelectSpells_rect = self.ui_txt_SelectSpells_rect.copy()
        moving_ui_txt_SelectSpells_rect.center = moving_ui_btn_SelectSpells_rect.center


        
        # Creating a text surface of the user input to be displayed
        typed_name = self.header_font.render(
            self.character_name,
            True,
            Colours.BLACK)
        
        # if name_entry_progress is greater than 0 or
        # character name stripped of blankspace is True
        # Meaning its becoming visible
        if self.name_entry_progress > 0 or self.character_name.strip():
            # Draw a rect
            pygame.draw.rect(
            self.trans_panel_surf, # Target surface for drawing 
            inputF_colour, # Colour 
            moving_name_inputF, # Target rectangle, for positioning
            border_radius=8) # Rounded corners

            # Giving the rect an outline
            pygame.draw.rect(
                self.trans_panel_surf,
                Colours.BROWN,
                moving_name_inputF,
                width=2,
                border_radius=8)


        # If the character name with space stripped out isn't bank
        if not self.character_name.strip():
            # UI prompt is fully opaque
            EntCharName_alpha = 255
        # charcter name being empty 
        else:                     
            EntCharName_alpha = int(self.name_entry_progress * 255)

        # Draw EntCharName components if they're not full translucent
        if EntCharName_alpha > 0:

            # Drawing the button rect around "Enter Character Name"
            pygame.draw.rect(
                self.trans_panel_surf,
                Colours.PARCHMENT,
                self.ui_btn_EntCharName_rect,
                border_radius= 8
            )

            # Givingthe button an outline
            pygame.draw.rect(
                self.trans_panel_surf,
                Colours.BROWN,
                self.ui_btn_EntCharName_rect,
                width=2,
                border_radius=8)

            
            # Bliting "Enter Character Name" to the trans panel
            self.trans_panel_surf.blit(self.ui_txt_EntCharName, self.ui_txt_EntCharName_rect)

        # making a variable that stores a calculation result
        # the moving input field's y value plus,
        name_inputF_txt_y = moving_name_inputF.y + (
            # , the moving input fields length minus the render objects length,
            moving_name_inputF.height - typed_name.get_height()
        ) // 2 + 3 # , floor divided by 2, plus 3 

        # drawing the user entered name,
        self.trans_panel_surf.blit(
            typed_name,
            # where this x,y pair calculate
            (moving_name_inputF.x + 20, name_inputF_txt_y))




        # Drawing the Stat Generation button
        pygame.draw.rect(
            self.trans_panel_surf, # Surface you're drawing too
            Colours.PARCHMENT, # Its colour
            moving_ui_btn_StatGen_rect, # position on screen
            border_radius=8)
        
        # The buttons border
        pygame.draw.rect(
            self.trans_panel_surf, # Surface you're drawing too
            Colours.BROWN, # Its colour
            moving_ui_btn_StatGen_rect, # position on screen
            width=2, # Making it just an outline
            border_radius=8)

        # Applying the ui txt
        self.trans_panel_surf.blit(
            self.ui_txt_StatGen, # Surface youre bliting
            moving_ui_txt_StatGen_rect) # target position




        # Drawing the Pick Race button
        pygame.draw.rect(
            self.trans_panel_surf, # Surface you're drawing too
            Colours.PARCHMENT, # Its colour
            moving_ui_btn_PkRace_rect, # position on screen
            border_radius=8)
        
        # The buttons border
        pygame.draw.rect(
            self.trans_panel_surf, # Surface you're drawing too
            Colours.BROWN, # Its colour
            moving_ui_btn_PkRace_rect, # position on screen
            width=2, # Making it just an outline
            border_radius=8)

        # Applying the ui txt
        self.trans_panel_surf.blit(
            self.ui_txt_PkRace, # Surface youre bliting
            moving_ui_txt_PkRace_rect) # target position




        # Drawing the Choose a Class button
        pygame.draw.rect(
            self.trans_panel_surf, # Surface you're drawing too
            Colours.PARCHMENT, # Its colour
            moving_ui_btn_ChsClss_rect, # position on screen
            border_radius=8)
        
        # The buttons border
        pygame.draw.rect(
            self.trans_panel_surf, # Surface you're drawing too
            Colours.BROWN, # Its colour
            moving_ui_btn_ChsClss_rect, # position on screen
            width=2, # Making it just an outline
            border_radius=8)

        # Applying the ui txt
        self.trans_panel_surf.blit(
            self.ui_txt_ChsClss, # Surface youre bliting
            moving_ui_txt_ChsClss_rect) # target position




        # Drawing the Spend SP button
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.PARCHMENT,
            moving_ui_btn_SpendSP_rect,
            border_radius=8)
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.BROWN,
            moving_ui_btn_SpendSP_rect,
            width=2,
            border_radius=8)
        self.trans_panel_surf.blit(
            self.ui_txt_SpendSP,
            moving_ui_txt_SpendSP_rect)




        # Drawing the Starting Feats button
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.PARCHMENT,
            moving_ui_btn_StartingFeats_rect,
            border_radius=8)
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.BROWN,
            moving_ui_btn_StartingFeats_rect,
            width=2,
            border_radius=8)
        self.trans_panel_surf.blit(
            self.ui_txt_StartingFeats,
            moving_ui_txt_StartingFeats_rect)




        # Drawing the Personality and Traits button
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.PARCHMENT,
            moving_ui_btn_PersonalityNTraits_rect,
            border_radius=8)
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.BROWN,
            moving_ui_btn_PersonalityNTraits_rect,
            width=2,
            border_radius=8)
        self.trans_panel_surf.blit(
            self.ui_txt_PersonalityNTraits,
            moving_ui_txt_PersonalityNTraits_rect)




        # Drawing the Select Spells button
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.PARCHMENT,
            moving_ui_btn_SelectSpells_rect,
            border_radius=8)
        pygame.draw.rect(
            self.trans_panel_surf,
            Colours.BROWN,
            moving_ui_btn_SelectSpells_rect,
            width=2,
            border_radius=8)
        self.trans_panel_surf.blit(
            self.ui_txt_SelectSpells,
            moving_ui_txt_SelectSpells_rect)



        


        
   



       




     # Creating an additional render of the same under different font'
        name_on_sheet = self.sheet_infofont.render(
            self.character_name,
            True,
            Colours.BLACK,
        )








        # Bliting the Return to Menu text to the corrospsonding surface
        self.return_button_surf.blit(self.return_text, self.return_text_rect)

        # Bliting the return buttons visual surface at the rectangle position
        self.trans_panel_surf.blit(self.return_button_surf, self.return_button_rect)







        self.trans_panel_surf.blit(self.center_panel_surf, self.center_panel_rect)







        self.trans_panel_surf.blit(self.sheet_panel_surf, self.sheet_panel_rect)


        # For each of these values
        for header_name in (
            "name",
            "lvl",
            "xp",
            "race",
            "class",
            "alignment",
            "deity",
            "size",
            "str",
            "dex",
            "con",
            "int",
            "wis",
            "cha",
        ):
            # getattr reads attributes dynamically: "name" becomes
            # self.name_header and "name_header_rect".
            # The f-string below changes only the suffix used to build each
            # attribute name, allowing one loop to serve all similar headers.
            header = getattr(self, f"{header_name}_header")
            rect = getattr(self, f"{header_name}_header_rect")
            self.trans_panel_surf.blit(header, rect)

        # Values sit 20 pixels below their labels; size also shifts right by
        # 10 pixels, while every tuple can contain a different offset.
        header_rect_offsets = (
            (self.name_header_rect, 0),
            (self.race_header_rect, 0),
            (self.class_header_rect, 0),
            (self.size_header_rect, 10),
            (self.deity_header_rect, 0),
            (self.alignment_header_rect, 0),
        )
        for header_rect, x_offset in header_rect_offsets:
            self.trans_panel_surf.blit(
                name_on_sheet,
                (header_rect.x + x_offset, header_rect.y + 20),
            )


        # This for loop is loop is using temporary variable names to 
        # iterate over the provided tuple
        for short_name, ability_name in (
            ("str", "Strength"),
            ("dex", "Dexterity"),
            ("con", "Constitution"),
            ("int", "Intelligence"),
            ("wis", "Wisdom"),
            ("cha", "Charisma")):
            # This local variable's values are being set by getting the values of the 
            # header rects generated above of the same name 
            # (It must exist for getattr to get a value)
            header_rect = getattr(self, f"{short_name}_header_rect")
            # The boarders rect, dynamically fed as the for loop feeds
            # short name to header_rect
            box_rect = pygame.Rect(
                header_rect.x - 8,
                header_rect.bottom + 4,
                44,
                28
            )
            # Width 1 gets you just the outline
            pygame.draw.rect(self.trans_panel_surf, Colours.BLACK, box_rect, width=1)

            # This variable is being set by using ability name as a key to an instance
            # of the characters ability score value
            score = self.NEW_CHARACTER.ability_scores[ability_name]
            # Base value for a None detection, other text of the valur of score
            score_text = "--" if score is None else str(score)
            # Making a render object
            score_surface = self.sheet_infofont.render(
                score_text, True, Colours.BLACK
            )
            # Blitting the render
            self.trans_panel_surf.blit(
                score_surface,
                score_surface.get_rect(
                    center=box_rect.center))



        self.trans_panel_surf.blit(
            self.lvl,
            (self.lvl_header_rect.x + 36, self.lvl_header_rect.y),

        )
        # self.trans_panel_surf.blit(
        #     self.xpfieldtest,
        #     (self.xpfieldtest_rect.x, self.xpfieldtest_rect.y),
        # )

        self.trans_panel_surf.set_alpha(self.get_fade_alpha())
        screen.blit(self.trans_panel_surf, (0, 0))

import pygame

from scripts.character_sheet import Character
from settings import Colours, HEIGHT, WIDTH


class Proposed_CC_Screen:
    def __init__(self):
        # Load static images once instead of repeatedly inside draw().
        self.image = pygame.image.load("Images/char_creation_menu.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (WIDTH, HEIGHT))

        # panel0 collects the interface and receives the fade alpha.
        # SRCALPHA allows it to store partial transparency for fading.
        self.panel0_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.panel0_surf_state = "hidden"
        self.fade_length = 300
        self.fade_start_time = None

        self.NEW_CHARACTER = Character()
        self.character_name = ""
        self.name_field_active = False
        self.race = ""
        self.class_name = ""

        # __init__ describes the setup order; implementation is divided below.
        # This is "separation of concerns": construction is organized by
        # responsibility, while each helper owns only the work for that area.
        self._setup_fonts()
        self._setup_panels()
        self._setup_name_entry()
        self._setup_return_button()
        self._setup_character_sheet()

    def _setup_fonts(self):
        # Fonts are shared resources: multiple labels reuse these objects.
        self.header_font = pygame.font.SysFont("High Tower Text", 24)
        self.ui_font = pygame.font.SysFont("Harrington", 20)
        self.sheet_headerfont = pygame.font.SysFont("Harrington", 14)
        self.sheet_infofont = pygame.font.SysFont("High Tower Text", 18)

    def _setup_panels(self):
        # A Rect stores both dimensions and position for a panel.
        # Rect.right and Rect.bottom are also useful for placing nearby UI.
        self.panel1_width = 300
        self.panel1_height = 640
        self.panel1_rect = pygame.Rect(
            5,
            (HEIGHT - 680) // 2,
            self.panel1_width,
            self.panel1_height,
        )
        self.panel1_surf = pygame.Surface(self.panel1_rect.size, pygame.SRCALPHA)
        self.panel1_surf.fill(Colours.TRANSLUCENT_BLACK)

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

        self.panel3_width = 445
        self.panel3_height = 680
        self.panel3_rect = pygame.Rect(
            self.panel2_rect.right + 10,
            (HEIGHT - self.panel3_height) // 2,
            self.panel3_width,
            self.panel3_height,
        )
        self.panel3_surf = pygame.Surface(
            self.panel3_rect.size,
            pygame.SRCALPHA,
        )
        pygame.draw.rect(
            self.panel3_surf,
            Colours.PARCHMENT,
            self.panel3_surf.get_rect(),
            border_radius=12,
        )

    def _setup_name_entry(self):
        # Static prompt setup; the player's changing text is rendered in draw().
        self.enter_name_prompt = self.header_font.render(
            "Enter Character Name:",
            True,
            Colours.PARCHMENT,
        )
        self.enter_name_prompt_rect = self.enter_name_prompt.get_rect(
            topleft=(self.panel1_rect.x + 15, self.panel1_rect.y + 8)
        )
        self.input_window_rect = pygame.Rect(
            self.panel1_rect.x + 7,
            self.panel1_rect.y + 40,
            self.panel1_rect.width - 14,
            30,
        )

    def _setup_return_button(self):
        # The button's Rect controls screen position; the text Rect controls
        # its position relative to the button surface.
        self.return_button_rect = pygame.Rect(
            self.panel1_rect.x,
            self.panel1_rect.bottom + 5,
            self.panel1_rect.width,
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
        self.return_text = self.ui_font (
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
            (self.panel3_rect.x + 10, self.panel3_rect.y + 10),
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
        self.xpfieldtest = self.sheet_infofont.render(
            "3,600,000",
            True,
            Colours.BLACK,
        )
        self.xpfieldtest_rect = self.xpfieldtest.get_rect(
            topleft=(self.xp_header_rect.x + 30, self.xp_header_rect.y)
        )
        self.xpfieldtest_surf = pygame.Surface(
            self.xpfieldtest_rect.size,
            pygame.SRCALPHA,
        )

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
        ability_y = self.class_header_rect.y + 200
        ability_positions = (
            ("str", "STR:", ability_y),
            ("dex", "DEX:", ability_y),
            ("con", "CON:", ability_y),
            ("int", "INT:", ability_y),
            ("wis", "WIS:", ability_y),
            ("cha", "CHA:", ability_y),
        )
        # Tuple unpacking separates one tuple into named variables. This line
        # turns ("str", "STR:", ability_y) into name, text, and y respectively.
        for name, text, y in ability_positions:
            self._make_sheet_header(
                name,
                text,
                (self.panel3_rect.x + 10, y),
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
            (self.panel3_rect.x + 10, self.panel3_rect.bottom -120))
        
        self._make_sheet_header(
            "cmd",
            "CMD:",
            (cmb_header_rect.right + 50, cmb_header_rect.y))



        
    def start_panel0_fade(self):
        # Change the fade state and record the first elapsed-time reference.
        self.panel0_surf_state = "fading"
        self.fade_start_time = pygame.time.get_ticks()

    def reset_panel0_fade(self):
        # Restoring hidden state makes get_fade_alpha() return transparent.
        self.panel0_surf_state = "hidden"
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

    def handle_mouseclick(self, position):
        # Active state changes only the field appearance and whether typing is
        # accepted; the return-button result is returned to the caller.
        self.name_field_active = self.input_window_rect.collidepoint(position)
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
        # Clear only the interface surface before rebuilding this frame.
        self.panel0_surf.fill((0, 0, 0, 0))
        screen.blit(self.image, (0, 0))

        self.panel0_surf.blit(self.panel1_surf, self.panel1_rect)
        self.panel0_surf.blit(self.enter_name_prompt, self.enter_name_prompt_rect)

        entry_field_colour = (
            Colours.WHITE if self.name_field_active else Colours.PARCHMENT
        )
        pygame.draw.rect(
            self.panel0_surf,
            entry_field_colour,
            self.input_window_rect,
            border_radius=8,
        )

        render_name = self.header_font.render(
            self.character_name,
            True,
            Colours.BLACK,
        )
        name_on_sheet = self.sheet_infofont.render(
            self.character_name,
            True,
            Colours.BLACK,
        )
        # Subtract the text height from the field height, then halve the
        # remainder. That calculated top coordinate vertically centers the text.
        enter_name_prompt_y = self.input_window_rect.y + (
            self.input_window_rect.height - render_name.get_height()
        ) // 2
        self.panel0_surf.blit(
            render_name,
            (self.enter_name_prompt_rect.x, enter_name_prompt_y),
        )

        self.return_button_surf.blit(self.return_text, self.return_text_rect)
        self.panel0_surf.blit(self.return_button_surf, self.return_button_rect)

        self.panel0_surf.blit(self.panel2_surf, self.panel2_rect)
        self.panel0_surf.blit(self.panel3_surf, self.panel3_rect)

        for header_name in (
            "name",
            "lvl",
            "xp",
            "race",
            "class",
            "alignment",
            "deity",
            "size",
        ):
            # getattr reads attributes dynamically: "name" becomes
            # self.name_header and "name_header_rect".
            # The f-string below changes only the suffix used to build each
            # attribute name, allowing one loop to serve all similar headers.
            header = getattr(self, f"{header_name}_header")
            rect = getattr(self, f"{header_name}_header_rect")
            self.panel0_surf.blit(header, rect)

        # Values sit 20 pixels below their labels; size also shifts right by
        # 10 pixels, while every tuple can contain a different offset.
        value_positions = (
            (self.name_header_rect, 0),
            (self.race_header_rect, 0),
            (self.class_header_rect, 0),
            (self.size_header_rect, 10),
            (self.deity_header_rect, 0),
            (self.alignment_header_rect, 0),
        )
        for header_rect, x_offset in value_positions:
            self.panel0_surf.blit(
                name_on_sheet,
                (header_rect.x + x_offset, header_rect.y + 20),
            )

        self.panel0_surf.blit(
            self.lvl,
            (self.lvl_header_rect.x + 36, self.lvl_header_rect.y),
        )
        self.panel0_surf.blit(
            self.xpfieldtest,
            (self.xpfieldtest_rect.x, self.xpfieldtest_rect.y),
        )

        self.panel0_surf.set_alpha(self.get_fade_alpha())
        screen.blit(self.panel0_surf, (0, 0))

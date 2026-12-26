# Imports
import pygame, sys
from settings import HEIGHT, WIDTH, FPS
from scripts.screens import (
    Character_Creation_Screen,
    MainMenuScreen,
    TitleScreen,
)


class Game:
    # Initialising the self attributes
    def __init__(self):


        # Initialising pygame
        pygame.init()
        # Setting the window size, variables stored in settings
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        # Setting the window title
        pygame.display.set_caption("Incandescence in Kindling")


        # Screens as I currently have them implemented
        self.TITLE_SCREEN = TitleScreen()
        self.MAIN_MENU_SCREEN = MainMenuScreen()
        self.CHARACTER_CREATION = Character_Creation_Screen()
        
        
        # Checker for the current screen 
        self.current_screen = "title"
        # Trigger condition for changing screens
        self.screen_change = True
        # Store the target screen for changinh
        self.new_screen = None
        # Sets condition for triggering a fade 
        self.fade_state = "in"
        # Gets the running game time in milliseconds
        self.fade_start_time = pygame.time.get_ticks()
        # How many milliseconds it will take the fade
        self.fade_length = 1000

        self.fade_overlay = pygame.Surface((WIDTH, HEIGHT))
        self.fade_overlay.fill("black")
        # Initialising a clock
        self.clock = pygame.time.Clock()


    # Method to 'Print' the right screen
    def draw_current_screen(self):
        if self.current_screen == "title":
            if (
                self.new_screen is None
                and self.fade_state == "in"
                and self.reverse_fader() <= 127
                ):
                self.TITLE_SCREEN.start_title_fade()

            self.TITLE_SCREEN.draw(self.screen)
        

        elif self.current_screen =="main menu":
            self.MAIN_MENU_SCREEN.draw(self.screen)

        elif self.current_screen == "character creation":
            self.CHARACTER_CREATION.draw(self.screen)

    # Set up method for fading screens
    def start_fade(self, target_screen):
        self.screen_change = True
        self.new_screen = target_screen
        self.fade_state = "out"
        self.fade_length = 300
        self.fade_start_time = pygame.time.get_ticks()


    # Processes the calculation for the gradient fade
    def fader(self):
        # Snapshotting the time
        current_time = pygame.time.get_ticks()
        # Initial calculation
        elapsed_time = (current_time - self.fade_start_time)
        # Getting the moving value of the fade, capped to 1 to 
        # prevent going over 255
        moving_value = min(elapsed_time / self.fade_length, 1)
        # Converting value for opacity use
        opactiy_conversion = int(moving_value * 255)

        return opactiy_conversion


    def reverse_fader(self):
        # Snapshotting the time
        current_time = pygame.time.get_ticks()
        # Calculation chain
        elapsed_time = (current_time - self.fade_start_time)
        moving_value = min(elapsed_time / self.fade_length, 1)
        reverse_value = (1 - moving_value)

        # Converting value for opacity use
        opactiy_conversion = int(reverse_value * 255)

        return opactiy_conversion


    # Processes the execution of the fade
    def transition_handler(self):
        # When screen change bcomes true
        if self.screen_change:
            # and fade state is out
            if self.fade_state == "out":
                # Capture pacity value
                current_opacity = self.fader()
                # Changing the opacity
                self.fade_overlay.set_alpha(current_opacity)              


                # Nested if checking for opacity value
                # When opacity is 255
                if current_opacity >= 255:
                    # Change screen state to the value of new screen 
                    self.current_screen = self.new_screen
                    if self.new_screen == "character creation":
                        self.CHARACTER_CREATION._reset_trans_panel_fade()
                    
                    # Change fade state to in
                    self.fade_state = "in"
                    # Trigger the fade moving??
                    self.fade_start_time = pygame.time.get_ticks()


            # unless fade state is "in"
            elif self.fade_state == "in":
                # Process a reverse transition movement
                current_opacity = self.reverse_fader()
                self.fade_overlay.set_alpha(current_opacity)


                if current_opacity <= 0:
                    if self.new_screen == "character creation":
                        self.CHARACTER_CREATION._start_trans_panel_fade()
                   
                    # Breaks the loop 
                    self.screen_change = False


            # Blit'ing the blackbackground
            self.screen.blit(self.fade_overlay, (0,0))


    # Game Loop Method
    def run(self):

        # Infinite loop
        while True:
            # Checking events within the game
            for event in pygame.event.get():
                # Checking for a quit
                if event.type == pygame.QUIT:
                    # Kill window
                    pygame.quit()
                    sys.exit()
            
            

                # If a Mouseclick event is detected,       
                elif event.type == pygame.MOUSEBUTTONDOWN:
                     # If it's the title screen 
                    if self.current_screen == "title":
                        # Trigger screen transition (fade in fade out 'effect')
                        # to main menu screen
                        # Need to rename to screen transition/ sceen fader
                        self.start_fade("main menu")


                    # If it's the main menu
                    elif self.current_screen == "main menu":
                        # and the click collides with the new character text rectangle
                        if self.MAIN_MENU_SCREEN.new_character_rect.collidepoint(event.pos):
                            # Trigger screen transition (fade in fade out 'effect')
                            # to character creation screen
                            self.start_fade("character creation")
                        # if point that was clicked was the continue rectangle
                        elif self.MAIN_MENU_SCREEN.continue_rect.collidepoint(event.pos):
                            print("Continue Selected")

                    # if the screen is character creation
                    elif self.current_screen == "character creation":
                        # Pass the input to character creation screen click handler
                        if self.CHARACTER_CREATION._handle_mouseclick(event.pos):
                            # If the handler returns true on the return button rect
                            # the fader is instigated to main menu
                            self.start_fade("main menu")

       
                
                # pass the input to the screens event handler
                elif event.type == pygame.KEYDOWN and self.current_screen == "character creation":
                    self.CHARACTER_CREATION._take_input(event)


            self.draw_current_screen()
            self.transition_handler()


            # Updating the display
            pygame.display.update()
            # Updating the clock, variable stored in settings
            self.clock.tick(FPS)


# Pythonic main function call
if __name__ == '__main__':
    # Initialise an instance of Game in game variable
    game = Game()
    # Run the variable
    game.run()

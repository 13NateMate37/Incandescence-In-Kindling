# Imports
import pygame, sys
from settings import HEIGHT, WIDTH, FPS
from screen_Class import TitleScreen, MainMenuScreen 


class Game:
    # Dunder init method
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
        
        
        # Comparison/Checker variable 
        self.screen_state = "title"

        
        # Transition Logic for fades
        self.screen_change = False
        self.new_screen = None
        self.fade_state = "out"
        self.fade_start_time = 0
        self.fade_length = 300
        self.BLACK_BACKGROUND = pygame.Surface((WIDTH, HEIGHT))
        self.BLACK_BACKGROUND.fill("black")


        # Initialising a clock
        self.clock = pygame.time.Clock()


    # Method to 'Print' the right screen
    def draw_current_screen(self):
        if self.screen_state == "title":
            self.TITLE_SCREEN.draw(self.screen)

        elif self.screen_state =="main menu":
            self.MAIN_MENU_SCREEN.draw(self.screen)


    # Set up method for fading screens
    def menu_transition(self, target_screen):
        self.screen_change = True
        self.new_screen = target_screen
        self.fade_state = "out"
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
        if self.screen_change:
            if self.fade_state == "out":
                # Capturing the opacity to use
                current_opacity = self.fader()
                # Changing the opacity
                self.BLACK_BACKGROUND.set_alpha(current_opacity)              

                # Nested if checking for opacity value
                if current_opacity >= 255:
                    self.screen_state = self.new_screen
                    self.fade_state = "in"
                    self.fade_start_time = pygame.time.get_ticks()


            elif self.fade_state == "in":
                current_opacity = self.reverse_fader()
                self.BLACK_BACKGROUND.set_alpha(current_opacity)

                if current_opacity <= 0:
                    self.screen_change = False


            # Blit'ing the blackbackground
            self.screen.blit(self.BLACK_BACKGROUND, (0,0))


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
            
            

                # Checking for mouse button click      
                elif event.type == pygame.MOUSEBUTTONDOWN:
                     # Update the screen state to main menu
                    if self.screen_state == "title":
                        self.menu_transition("main menu")
                    # If the screen_state is main menu load the buttons
                    # Click not implemented yet 
                    elif self.screen_state == "main menu":
                        if self.new_character_rect.collidepoint(event.pos):
                            print("New Character Selected")
                        # if point that was clicked was the continue rectangle
                        elif self.continue_rect.collidepoint(event.pos):
                            print("Continue Selected")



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

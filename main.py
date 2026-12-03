# Imports
import pygame, sys
from settings import HEIGHT, WIDTH, FPS


class Game:
    # Dunder init method
    def __init__(self):


        # Initialising pygame
        pygame.init()
        # Setting the window size, variables stored in settings
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        # Setting the window title
        pygame.display.set_caption("Incandescence in Kindling")


        # Comparison/Checker variable 
        self.screen_state = "title"

        
        # Transition Logic
        self.screen_change = False
        self.new_screen = None
        self.fade_state = "out"
        self.fade_start_time = 0
        self.fade_length = 300
        self.blkbground = pygame.Surface((WIDTH, HEIGHT))
        self.blkbground.fill("black")


        # Loading title image
        self.title_image = pygame.image.load("Images/title_menu.jpg")
        self.title_image = pygame.transform.scale(self.title_image, (WIDTH, HEIGHT))


        self.main_menu_image = pygame.image.load("Images/main_menu.jpg")
        self.main_menu_image = pygame.transform.scale(self.main_menu_image, (WIDTH, HEIGHT))


        # Step 1, initalise font by storing an instance of the class
        # in a vairable
        # Creating the project title
        self.title_font = pygame.font.Font(None, 48)
        # Step 2, 'render' a surface by storing a call of the render()
        # to a new variable
        # Generating and storing a render
        self.title_surface = self.title_font.render(
            "Incandescence in Kindling", True, "White"
        )
        # Step 3, Give it a position with a rectangle
        # giving it a rect
        self.title_rect = self.title_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 280)
        )                                     # Offset

        # Title card message to progress to menu
        self.title_message_font = pygame.font.Font(None, 40)
        self.title_message_surface = self.title_message_font.render(
            "Mouse click to continue", True, "white"
        )
        self.title_message_rect = self.title_message_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 )
        )


        # Step 1, Making the menu font
        self.menu_font = pygame.font.Font(None, 36)
        # Step 2, Making the surfaces
        self.new_character_surface = self.menu_font.render(
            "New Character", True, "white"
        )
        self.continue_surface = self.menu_font.render(
            "Continue", True, "white"
        )
        # Step 3, Making the rectangles
        self.new_character_rect = self.new_character_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 50)
        )                                    # Offset

        self.continue_rect = self.continue_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 + 10)
        )                                    # Offset



        # Initialising a clock
        self.clock = pygame.time.Clock()


    def draw_current_screen():
        

    def menu_transition(self, target_screen):
        self.screen_change = True
        self.new_screen = target_screen
        self.fade_state = "out"
        self.fade_start_time = pygame.time.get_ticks()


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


    def transition_handler(self):
        if not self.screen_change
             # Transition checker
            if self.screen_change:
                # Capturing the opacity to use
                current_opacity = self.fader()
                # Changing the opacity
                self.blkbground.set_alpha(self.fader())
                
                
                if current_opacity >= 255:
                    self.screen_state = self.new_screen
                    self.screen_change = False

                self.screen.blit(self.blkbground, (0,0))


    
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


            # Drawing the title screen
            if self.screen_state == "title":
                self.screen.blit(self.title_image, (0,0))
                self.screen.blit(self.title_surface, self.title_rect)
                self.screen.blit(self.title_message_surface, self.title_message_rect)


            # Drawing the main menu 
            if self.screen_state == "main menu": 
                self.screen.blit(self.main_menu_image, (0,0))
                self.screen.blit(self.new_character_surface, self.new_character_rect)
                self.screen.blit(self.continue_surface, self.continue_rect)

               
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

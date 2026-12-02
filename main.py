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
       pygame.display.set_caption("Incandessence in Kindling")
       # Creating the project title
       self.title_font = pygame.font.Font(None, 48)
       self.title_surface = self.title_font.render(
           "Incandessence in Kindling", True, "White"
       )
       self.title_rect = self.title_surface.get_rect(
           center = (WIDTH // 2, HEIGHT // 2)
       )
       # Initialising a clock
       self.clock = pygame.time.Clock()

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

            # Drawing the screen
            self.screen.fill("black")
            # Drawing the title
            self.screen.blit(self.title_surface, self.title_rect)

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

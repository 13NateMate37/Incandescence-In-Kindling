import pygame
from settings import HEIGHT, WIDTH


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
        )

        self.title_fade_starter = None
        self.title_fade_length = 1000



        # Click to continue message
        self.continue_message_font = pygame.font.SysFont("Harrington", 40)
        # Render sruface for click to continue
        self.continue_message_surface = self.continue_message_font.render(
            "Click to continue", True, "white"
        )
        # Rect for the surface
        self.continue_message_rect = self.continue_message_surface.get_rect(
            center=(WIDTH // 2, HEIGHT // 2)
        )


    def start_title_fade(self):
        if self.title_fade_starter is None:
            self.title_fade_starter = pygame.time.get_ticks()

    # Process the fade
    def get_fade_alpha(self, start_time, duration):
        
        # Gives a 0 to keep the opacity value 0
        if start_time is None:
            return 0
        # A calculation of the captured time - the start time
        # Getting the current time in milliseconds,
        # Subtracting the recorded start time gives how long,
        # the fade has been running.
        elapsed_time = pygame.time.get_ticks() - start_time
        # The above value is divided by 300 ran through min
        # Getting a moving value each frame the method is called
        progress = min(elapsed_time / duration, 1)
        # progress is translated to an opacity readable value and returned
        return int(progress * 255)

    # Drawing method
    def draw(self, screen):
        screen.blit(self.image, (0, 0))

        # Storing a vlaue that makes the text fully transparent
        text_alpha = self.get_fade_alpha(
            self.title_fade_starter,
            self.title_fade_length
        )

        # Applying that to the surfaces 
        self.title_surface.set_alpha(text_alpha)
        self.continue_message_surface.set_alpha(text_alpha)

        screen.blit(self.title_surface, self.title_rect)
        screen.blit(self.continue_message_surface, self.continue_message_rect)

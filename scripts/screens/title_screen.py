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
        self.title = self.title_font.render(
            "Incandescence in Kindling", True, "White"
        )
        # Generating a rect for the render
        self.title_rect = self.title.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 280)
        )
        # Trigger value
        self.title_fade_starter = None
        # Time it takes to fade
        self.title_fade_length = 2000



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

        # Trigger value
        self.continue_fade_starter = None        
        # Time it takes to fade
        self.continue_cycle_length = 1800

        

    # Set the title fader a numeric value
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


    # An animation like effect
    def get_pulse_alpha(self, start_time, cycle_length):
        if start_time is None:
            return 0
        # Set a changing variable
        elapsed_time = pygame.time.get_ticks() - start_time
        # Progress calculation
        progress = (elapsed_time % cycle_length) / cycle_length
        # Setting up a moving calculation 
        alpha_value = 2 * progress if progress < 0.5 else 2 * (1 - progress)
        # Returning the value
        return int(alpha_value * 255)


    # Drawing method
    def draw(self, screen):
        screen.blit(self.image, (0, 0))


        # Calculate the title text's current opacity (0 = transparent, 255 = opaque)        
        title_alpha = self.get_fade_alpha(
            self.title_fade_starter,
            self.title_fade_length
        )

        if ( # if title fade starter has a value and continue fade starter is None
             # and the get_tickc value minus the title fade starter value is 
             # greater than or equal to the title fade length,,
            self.title_fade_starter is not None
            and self.continue_fade_starter is None
            and pygame.time.get_ticks() - self.title_fade_starter >= self.title_fade_length
            ):
            #,, the continue fade starter value is the sum of the title fade values 
            self.continue_fade_starter = ( 
                self.title_fade_starter + self.title_fade_length
            )


        # Running the variable through the pulse animation 
        continue_alpha = self.get_pulse_alpha(
            self.continue_fade_starter,
            self.continue_cycle_length,
        )
        
        
        # Applying the alpha variables to the surfaces 
        self.title.set_alpha(title_alpha)
        self.continue_message_surface.set_alpha(continue_alpha)
        
        screen.blit(self.title, self.title_rect)
        screen.blit(self.continue_message_surface, self.continue_message_rect)

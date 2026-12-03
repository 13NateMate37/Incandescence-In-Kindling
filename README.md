# Incandescence In Kindling

Fancy readme info coming soon.

## Changelog / Completed

### Screen classes and transitions

- Extracted title-screen and main-menu visuals and drawing into `TitleScreen` and `MainMenuScreen` classes.
- Added a timed fade-to-black and fade-in transition from the title screen to the main menu.
- Menu-option click handling still needs to be connected to the rectangles owned by `MainMenuScreen`.

### Title screen progress

- Added a title screen with a **Mouse click to continue** prompt.
- Added screen-state tracking that starts on the title screen and switches to the main menu state on a mouse-button press.
- Loaded separate title and main-menu background images; drawing the main-menu screen is still in progress.
- Image source: [Orion Nebula - Hubble 2006 mosaic](https://upload.wikimedia.org/wikipedia/commons/archive/0/07/20060911215053%21Orion_Nebula_-_Hubble_2006_mosaic.jpg).

### Menu interaction iteration

- Added left-click detection for the **New Character** and **Continue** labels.
- Clicks currently print the selected option to the terminal.

### Pygame foundation

- Added a Pygame window using the configured width, height, and frame rate.
- Added a game loop that draws the project title and menu labels.
- Added static **New Character** and **Continue** choices.
- Added handling for closing the game window.


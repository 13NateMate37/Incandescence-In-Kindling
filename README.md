# Incandescence In Kindling

My evloved outlet for writing my own ttrpg narative and expanding my programming skills. This project is a work in progress, and I am learning as I go.

I am currently using VScodes inbuilt CoPilot AI as a teaching assistant as I try to actually learn. A large part of the current progress is due to it but I am trying to digest and learn the logic of it as I go. 

Initially starting as a fun way to practice streamlit, I am drifting away from the root of needing to learn streamlit and choosing to cultivate the more raw Python skills I was taught.

Eventually I'll link it back round to what I went to university for, but for now I am just trying to learn and have fun with it while making a serious point of learning. 

Life sure has a funny way of bringing things around, 

while wishing you could've figured things out sooner, you can only move forward and learn from the past. 

## Reference images
Additional image refernce, img not in use 
https://science.nasa.gov/wp-content/uploads/2023/04/440596main_STScI-2006-01q-full_full-jpg.webp

https://throughlightandtime.com/lrgb-nebulaother/ 

## Key Formulae

### Centering a rectangle on the screen

```python
panel_x = (WIDTH - panel_width) // 2
panel_y = (HEIGHT - panel_height) // 2
```

Subtract the rectangle's width or height from the corresponding screen
dimension, then divide by two to find its top-left position when centered.
`//` uses floor division, giving whole-pixel coordinates. For the 1280×720
window and a 640×300 panel, this places the panel at `(320, 210)`.

## Current Objectives

### Character creation

2. **Choose an ability-score method**
   - Add controls for **4d6 drop lowest** and **Point Buy** to the character-creation UI.
   - Track which method is selected and display controls for that method.
   - Keep method selection, draft scores, and the character name as distinct pieces of creation state.

3. **Implement 4d6 drop-lowest scores and assignment**
   - Reuse the existing roller in `Stat_Array_Generation.py` to generate six values.
   - Display the values and the six abilities: Strength, Dexterity, Constitution, Intelligence, Wisdom, and Charisma.
   - Let the player assign each value to one ability, and show which values and abilities are still unassigned.
   - Prevent reusing a value or assigning multiple values to the same ability.
   - Treat this method as complete only after all six assignments are valid.

4. **Implement Point Buy**
   - Let the player select a campaign budget from the existing options.
   - Display each ability's current score with controls to increase or decrease it.
   - Update the budget remaining after each change using the existing Point Buy costs.
   - Enforce the allowed score range and prevent spending beyond the budget.
   - Replace terminal-input interaction with Pygame controls and test budget boundaries.

5. **Review and create the character**
   - Show the name and all six final ability scores before confirmation.
   - Require a non-blank name and six valid scores; for Point Buy, also validate the budget.
   - On confirmation, create a `Character` and populate its ability-score dictionary.
   - Allow the player to go back and revise choices before confirming.

## Changelog / Completed

### Character-creation information panel

- Added center-panel messages for the welcome screen, name entry, Stat Generation, Standard Array, Point Buy, race, class, skill points, feats, personality, and spells.
- Updated the click handler to select the matching message for each option, toggle the name-entry and Stat Generation controls, and return to the welcome message after clicking elsewhere.
- Stored hitboxes for the moving buttons so their click areas follow their animated positions; Standard Array and Point Buy are only selectable while their menu is open.
- Kept name-entry visibility separate from keyboard focus.
- Remaining work: render messages containing newline characters as multiple lines; `pygame.font.render()` renders one line at a time.

### Character-creation progression buttons

- Added setup and drawing for the character-creation buttons built so far: Enter Character Name, Stat Generation, Pick Your Race, Choose A Class, Spend Skill Ranks, Starting Feats, Personality & Traits, and Select Spells.
- Introduced progress-based animation for the name-entry field and the buttons below it, so they move with the expanding and retracting field.
- Gained a better understanding of the iterative development workflow: separating UI setup, state, positioning, and drawing, then testing each step.

### Screen refactoring and naming conventions

- Reviewed separation of concerns and moved Pygame setup into `_setup_*()` helpers where practical:
  `_setup_image()`, `_setup_fonts()`, `_setup_menu_buttons()`, `_setup_title_msgs()`, and `_setup_character_sheet()`.
- Kept `__init__` as short setup orchestration and left `draw()` responsible for rendering.
- Used `pygame.Rect` objects as the source of UI position and size, including relative placement from nearby rectangles.
- Kept surfaces and rectangles as separate objects: surfaces hold rendered pixels or transparency, while rectangles hold position and size.
- Used `setattr()` and `getattr()` for repetitive character-sheet header attributes, while preserving explicit setup for the small main-menu layout.
- Reviewed tuple unpacking, `for` loops, `zip()`, f-strings, `setattr()`, `getattr()`, and dynamic attribute names.
- Clarified Python naming conventions: lowercase snake_case modules, PascalCase classes, snake_case methods and attributes, and uppercase snake_case constants.
- Moved fixed title-animation durations into class constants and kept changing timestamps as instance attributes.
- Separated the `start_title_fade()` method from the `title_fade_start_time` attribute so they cannot overwrite one another.
- Updated title fade timing references to use `title_fade_start_time`, `TITLE_FADE_LENGTH`, `continue_fade_start_time`, and `MSG_FADE_CYCLE`.
- Confirmed that setup helpers must be called from `__init__` and that methods which assign instance attributes do not need to return values.

### Character-creation fade on re-entry

- Reset the character-creation panel fade whenever that screen is entered, then start its visible fade after the overall transition reveals the background.
- This was prompted by the panel fade not replaying visibly when returning to character creation; starting its timer while the global overlay was fully black concealed the animation, because Copilot starting its scope breeching suggestions again rather than being straight forward.

### Character-creation panel layout

- In the character-creation screen initialization, add state for the draft name and whether the name field has focus.
- Define the input field's position and size, then draw its label, outline, and current text in the screen's draw method.
- In the game loop, route mouse clicks to the creation screen while it is active; use the field bounds to update focus.
- Route keyboard events to the creation screen only while it is active. Update the draft name when the field has focus, including typing printable characters and deleting with Backspace.
- Choose a maximum length that fits the field. Check spaces, empty input, clicking outside the field, and typing while another screen is active.

- At the user's request, made an AI-assisted cleanup because using each panel's `pygame.Rect` as the source for its position and size seemed cleaner.
- Panel surfaces now use their rectangle sizes, and the name label and input field are positioned relative to the left panel.
- The center panel's horizontal position is derived from the left panel, and its vertical position uses its own height; the current layout is preserved.

### Screen classes and transitions

- Organized `TitleScreen`, `MainMenuScreen`, and `Character_Creation_Screen` into separate modules in `scripts/screens/`.
- Re-exported the screen classes from the `screens` package and updated the game entry point to import them there.
- Added a timed fade-to-black and fade-in transition from the title screen to the main menu.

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


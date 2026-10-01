# Main and Display Architecture

This notebook gives a brief overview of the logic behind the design of the Display.py and core Main.py files. Documentation is here to have referential context for other notebooks.

Terminal-based interactivity was chosen for this project based on the medium's simplicity; as this project is meant more primarily as both a portfolio showcase and a semi-tutorial of Python logic and features, I opted to not implement a formal GUI system to avoid overcomplicating the project's scope.

---

## Card ID's
For the purpose of general "playability", Cards are targeted in-game using the generated String attribute `.id`. After a Card is instantized, a private function populates the `Card.id` value with a two-char String: the first char is spliced from the Rank name or value -- 2-9, T for 10, and J/Q/K/A -- and the second char is spliced from the Suit name (with different rules for Jokers: BJ and RJ for Black Joker and Red Joker). The formatting of this variable is inspired by chess notation, where a chess piece is identified by its char abbreviation and destination square (e.g. "Nc3" indicates the player's nearest legal Knight moves to square C3). Cards also generate their full String name ("King of Hearts") stored in the `.name` variable, to be used for debugging or specific printing purposes.

## Displaying Cards
The `__str__` method of the Card object formats the `.id` String with a white background and the font characters dynamically based on the Card's Color attribute. Cards that are flipped face-down will instead show two question marks \"??\" on a white background. Within this formatting style, Cards displayed adjacent to each other will be separated by a space or comma for ease of differentiation.

---
## Program Framework

### display.py
When rendering text to a terminal for a game's playing field, it's useful to design a custom Display class that takes game-specific data and pre-formats it to a consistent visual output. Within our project, we utilize the custom class "`DisplayManager`" from the display.py file to print game headers and fields, to clear the screen, and to visually format user input and error messages. This is mostly a simple utility class/file and doesn't need much explanation.

### main.py
The current main.py file similarly doesn't need much explanation: it generates a `DisplayManager()`, prints a header for the PyCards project, lists available games, then expects an int as the user input to select the game. Once a game is selected, the Main loop passes the same DisplayManager to the game to keep terminal state congruent.
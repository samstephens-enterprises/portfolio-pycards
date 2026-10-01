# The Game of Solitaire
With a solid foundation (no pun intended!) of static Enum values, Card objects, and Stack management, card game rules can be written more literally in Python's syntax (e.g. `if target_card.value >= base_card.value`), while still utilizing Python-efficient ways of managing data. For this portfolio example, I'll demonstrate the logic for the game of Solitaire, as it's a very common single-player card game that only utilizes comparative logic (no extra point systems, no Jokers, etc.).

## Parameters of Solitaire Play
It's assumed that the reader is generally familiar with the rules of Solitaire: the structure of the field and piles, the \"method\" of play, the win conditions, etc. For the sake of the programming tutorial, it's helpful to outline the operations our game needs to perform, in no particular order (excluding general functions: getting/interpreting user input, rendering the play field, etc.):
- Generate multiple groups of Stacks: the Foundation (one Stack per Suit) and the Tableau (seven Stacks).
- Manage moving a single Card object between specified Stacks.
- Enforce game conditional logic when pushing a Card to the Foundation: pushed Card must match Suit and must be one Rank higher than top Card of receiving Stack.
- Manage moving a sub-Stack of Cards, but only when moving to another Tableau Stack.
- Enforce game conditional logic when moving a Card between Tableau Stacks: pushed Card must not match Colors and must be one Rank lower than top Card of receiving Stack.
- When the last Card with `faceup=True` in a Tableau Stack is popped, the Tableau Stack must `.flip()` its new top Card to reveal its face.

Within this generalized outline of the game's ruleset, there are at least four conditional checks related to Card attributes, which are fairly straightforward to represent due to how thoroughly our Card values are structured. The real work of this game is determining the order of operations and how target Cards and Stacks are specified by the player.

---

## Stack Initialization and Custom Methods

"Within the Solitaire class' `__init__` method, we declare the piles for Solitaire by combining the custom Stack type with other Python collections:
1. The Tableau is declared as a `list[Stack]`, allowing us to later generate piles of Cards that can/will be emptied without removing them from play.
2. The Foundation is declared as a `dict[Suits, Stack]`, using our `Suits` Enum as the datatype for the key and `Stack` as the value for each entry.
3. The Waste pile for newly dealt Cards is generated as an empty Stack, and the new Deck is generated with `ace_high=False` and `jokers=False`.
4. Four `Stack`s are added to the Foundation - one per value in Suits, to clearly define each pile's role in the game.
5. A `for-in-range` loop generates Stacks in the Tableau and populates them with Cards based on their index position (the first pile receives one Card, the second two Cards, etc.) up to 7. This loop also manages flipping dealt Cards back to face-down, excluding the last/top Card in each Stack.

### Waste/Deck Management
With the playing field set up using Stacks, we only need one custom function related to moving Cards between Stacks for this game: `deal_card()`, which handles dealing Cards from the Deck to the Waste Stack and returning the Cards in the same order as drawn. All other Card-moving methods utilize the custom Stack methods for copying Cards for rule checks and moving individual or sub-Stacks of Cards.

---

Within this project's architecture, the `game_loop()` expects user input to be formatted as \"Target Destination\", where Target is either the `.id` of a desired Card, or the option to Deal a new Card or Quit the game. The latter two actions are simple to parse in the user-input loop using `if input_string == \"D\": self.deal_card()` and `if input_string == \"Q\": break`. The former operation takes the `input_string` and splits it, checks if it matches 2 values total, then passes the first value as the source `Card.id` and the second value as the expected variable for the destination pile.

### find_target_card()
"Solitaire's playing field has three possible sources for Cards to come from: the Waste Stack, one of the Foundation Stacks, or one of the Tableau Stacks. This is the only method that utilizes the `Card.id` value in the game, handily resolving the `.id` to its literal Card object for the rest of the active `game_loop()` cycle. If a Card is found, the method returns a Tuple containing the target Card and its containing Stack, without reference to where it "lives" on the board:
1. The function checks if `self.waste` is populated, then checks if the top Card's `.id` matches the formatting of the `input_string`'s `card_id` value.
2. If no return, the function then similarly checks each `self.foundation` pile.
3. Because Card movability is determined by its visibility, the Tableau check goes through each pile and compares each `faceup=True` `Card.id` to the target string, then returns the Card and its Stack.
This generalized approach allows future functions to simplify their comparison logic by segregating pile-specific game rules to separate methods. The returned Card is then assigned to a new variable `target_card` within the loop, with its containing Stack assigned to `source_stack`.

### find_target_pile()
This method operates similarly to the `find_target_card()` method, except there are only two possible Stack groups for Cards to be sent: the Foundation or the Tableau. Because this method takes the actual Card object as the `source_card` argument, the search/comparison logic is even simpler than before, matching the `dest_str` to the Foundation or Tableau, and returning the matching Stack if found. A valid Stack is returned and assigned to the `target_stack` variable in the loop.

---

## Validating and Executing Moves
At this point in the loop, to enable the way we've designed the following methods, a new variable `moving_stack` is generated by copying a new Stack from `source_stack` using `target_card` as the index; this is intended to handle the case of moving sub-Stacks of Cards between Tableau Stacks, but also converts individual top-Cards into a single-Card Stack so the following methods don't have to duplicate logic for handling individual Cards or Stacks of Cards.

### is_move_valid()
There are two core rules in Solitaire for moving Cards to different piles:
1. Pushed Foundation Cards must be of the same Suit and one Rank higher than the current top Card of the receiving Foundation Stack (unless the Pushed Card is an Ace to an empty Stack);
2. Pushed Tableau Cards must be of a different Color and one Rank lower than the current top Card of the receiving Tableau Stack (unless the Pushed Card is a King to an empty Stack).

The resulting method takes four arguments from the game loop: `source_pile` for the temporary `moving_stack`, `moving_card` for the `target_card`, `target_stack` for the `target_pile`, and `dest_type` for the `destination_str`. Because we soft-cast our `target_card` and potential co-contents of `source_pile` into `moving_stack`, this function assigns the first index of this Stack to `bottom_card` and the last index of the `target_pile` stack as `top_card` for rule validation. From there, the conditional logic is easy to literally represent through if-checks in the codebase.

### execute_move()
The final rule-based method method simply takes `moving_card`, `source_pile`, and `target_pile` as arguments from the loop, then extracts a Stack from `source_pile` using `moving_card=target_card` as the index, extends `target_pile` with the new Stack, then increments `self.moves_made`. The method also handles the \"Tableau Stack Reveal\" logic of flipping the face of the topmost face-down Card if it becomes the new top Card of the Stack."

---

## The Gameplay Loop
With the game logic represented in concise functions, we can now outline how the `game_loop()` function works for the game of Solitaire:
1. **Render Field State:** Using the input DisplayManager and the method `generate_field_lines()`, the game gets and formats the `__str__` values for each Stack in the game: the Waste and Foundation piles only return their top Card, and the Tableau piles display all Cards face-up or face-down for ease of identification within the Stack list.
2. **Check Win Condition:** Using the method `check_win_condition()`, the game determines if all four Foundation Stacks contain 13 total Cards, which indicates that all Cards have been played off the Tableau and onto the Foundation. If True, the loop prints a Win and then returns.
3. **User Prompt:** The loop takes the `input_string` variable from the user, continuing the loop if an empty input is made.
4. **Parse Input:** The `input_string` goes through two if-else checks to determine if the input is to D(eal) or Q(uit), triggering either `self.deal_card()` or `return` as a result. If neither of these trigger, `input_string` is split into `card_id` and `destination_str` variables.
5. **Search:** Using the `find_target_card()` and `find_target_pile()` methods, the former two variables are extrapolated into three more: `target_card` for the resolved `Card.id`, `source_pile` for the Stack that contains `target_card`, and `target_pile` for the resolved `destination_str` Stack.
6. **Validate & Execute**: These new variables are passed into the `is_move_valid()` method and, if True is returned, into `execute_move()` to enact the Card/Stack changes.
# Generating a Deck of Cards

## Card Stack Management
The next step in this project was outlining the structures and methods used to manage individual and multiple `Cards` congruently, similarly to how one would manage physical cards in a game.

Given the possibility of a game utilizing multiple decks of cards, meaning `Card`s with duplicated values could exist within any declared collection, the logical choice of options in the Python language became the List type (`list[Card]`). I additionally determined it was useful to use unified custom methods for managing Cards, specified or unspecified, from within the List. From there, I defined the `Stack(UserList)` class to function as a custom wrapper for bulk `Card` movement functions to be used within the project.

### Stack Methods
- **Dunder Methods.** Because the core data type of the `Stack` extends the UserList collection type, I was able to utilize existing dunder methods to handle contained `Card` objects appropriately. This includes `__iter__` for for-in loops, `__len__` for the list size, `__getitem__` for object peeking, and `__bool__` to determine if `Card`s are loaded to the `Stack` or not. For the sake of terminal playability, the `__str__` method to is overridden to print a long string of all contained `Card`s, separated and contained within brackets ("[ ]").
- **Popping Cards.** `Card`s can be retrieved from `Stack`s in multiple ways via the `pop_card()` method: if a Card is provided, the function pops that `Card`; if an int is provided, the `Card` at that index within the list is popped; and if no parameter is provided, the top `Card` is popped from the Stack.
- **Popping a Stack.** The `pop_stack()` method can split sub-`Stack`s off of existing `Stack`s using similar logic to `Card`s, except the functionality for randomized `Card`/`Stack` is removed, as generally game rules specify what indexes a Stack should be cut at.
- **Pushing Cards or Stacks.** The logic for pushing `Card`s or `Stack`s to a receiving `Stack` is fairly similar, handling inserting above/after a specified `Card` or int index within the `Stack`. In the case of pushed `Stack`s, the pushed `Stack`'s `Card`s are inserted in order via slicing.
- **Random and Shuffle.** The methods `pop_random()` and `shuffle` utilize the default `random` package for their respective functionalities.

---

## Deck Generation
The `Deck` extends the `Stack` type to serve as the initial repository of `Card` objects used in games. Programmatically there are two attributes that differentiate a Deck from a Stack:
- New `Deck`s always returns 52 (or 54 for Jokers) `Card` objects and are always shuffled; `Stack`s can be instantized without being populated with `Card`s.
- `Stack`s don't inherently manage the .faceup property of Cards, whereas the Deck always hides Cards from Player view by enforcing its contained Cards `.faceup` values are False.

New `Deck` objects take two Bool parameters: `ace_high` to determine the range of Ranks to generate (resulting in (2,15) or (1,14) being used within the `__init__` for-in loop), and `jokers` to determine if additional Joker Cards are generated/added after the initial 52.

The `Deck` class adds two static methods, `_ensure_face_down` and `_ensure_face_up`, to extend the inherited Stack methods by managing `Card.faceup` as described before: popped Cards are switched to True, and pushed Cards are switched to False. Both `push_()` methods also automatically shuffle the deck.

Because new Decks replicate physical deck management by generating one set of 52 Cards, games are expected to incorporate proper `Card` management for rounds/sequences of play in a game, ensuring `Card`s in-play aren't "lost" by hiding within a Stack or being accidentally dropped by a pop method.
# Generating Cards as Objects

## Card Data and Variables
In a development scenario like this portfolio piece, where all working data is known at runtime, our initial step in creating Card Objects is to identify and assign the key traits and variables that playing cards represent, within the context of any card game, as simple data types.

### Inherent Card Information
1. **The visibility of the Card's "face".** If a physical playing card is placed \"face-down\", the card's information is hidden from player view. This state is easily represented using the Boolean variable `faceup`, with True and False representing the literal visibility of the Card in both the `__str__` method and the result of the `Card.name` attribute. It also handily helps determine if a Card is findable within a Stack or generally "usable" within a game.
2. **The Color of the Card.** Traditional card decks utilize two colors, most commonly Red and Black. Because this is a binary attribute (one or the other), a Card's Color is often efficiently represented in other code examples using a Boolean value (e.g. `if Card.is_red == True:`). Because we are trying to represent Card data as literally as possible (as well as some additional factors explained below), the two possible Colors Red and Black return an int-based Tuple RGB value for String displays.
3. **The four possible Suits.** Traditional card decks utilize the four French-based suits of Hearts ♥, Diamonds ♦, Spades ♠, and Clubs ♣. Cards assigned either of the former Suits duo are colored Red, and the latter duo are colored Black; this indicates a kind of one-to-many relationship between Colors and Suits, which has to be resolved on Card instantization. For the sake of the compact terminal display, Suits store and return the Unicode icon for each Suit as a String.
4. **The hierarchal range of Ranks.** While each suit in a standard deck contains thirteen (13) unique cards, over a third of these cards don't utilize an integer for Rank representation: a traditional Suit contains the numerical cards 2 through 10, and the additional String-names Jack, Queen, King, and Ace. For comparative ranking, card games generally considers the Jack, Queen, and King cards as the equivalent integer values of 11, 12, and 13. Aces can be variably assigned a low rank (1) or high rank (14), meaning that while a Suit always contains 13 uniquely-ranked Cards, the Rank integer range of a Suit in the Deck will be either 1-13 or 2-14.

### The optional Joker Cards
Some games utilize the additional optional pair of Joker cards in the deck; Jokers are commonly used as wildcards (mirroring a random Card's attributes), trump cards (winning a comparative check regardless of another Card's Rank or Suit), or otherwise trigger game-specific rules. Unlike the other cards, Jokers technically don't utilize a Rank or a Suit, relying on Color to differentiate between the two. This means that game rules utilizing Rank or Suit checks need to know how to handle Cards without Ranks or Suits for Joker-specific actions.

---

## Enum Declarations
Choosing to use Enums to organize our static variables alligns with using optimal Python code to represent and process Card attribute types as "literally" and efficiently as possible. Because all the values we are working with within a deck are known on program start, declaring all card-related data as Enums allows for information to continue to be represented literally, while reducing the complexity of comparative logic. Another efficiency it allows for is the use of the `Enum.name` and `Enum.value` system to re-use declared data: we can use the Enum member of `Rank.QUEEN` for comparative checks, its int `.value` of 12 for math operations, and the literal string via `.name` for formatting Card names and IDs.

### Ranks
Declaring Ranks using the Enum structure smartly restricts game rule checks to the valid Ranks within the IntEnum (`Card.value = Ranks.KING.value`), instead of using a changeable list index as a "magic number" int (`Card.rank_value = ranks.index("King")`) or allowing a non-valid int into the parameter (`card.rank_value = 26`). Within the Ranks Enum, Jokers are set to have a value of 0, to reflect their ambiguous impact on most games and help bypass for-each checks in games where Jokers aren't considered. Aces are declared twice as `ACE_LOW` and `ACE_HIGH`, to reflect the possible assignments of an Ace Card in games.

The `Ranks` Enum also utilizes simple custom methods to supply the formatted Rank properties `Ranks.name` and `Ranks.char` for Rank-related String formatting, used for later `Card.name` and `Card.id` generation.

### Colors and Suits
Colors and Suits are similarly declared as basic `String`-based Enums. Because of the one-to-many relationship between Colors and Suits described earlier, a Card's Color is determined via the `Suits.color` function property, which is passed into the `Card.color` variable after Card instantization.

---

## Card Declaration
Cards are declared as objects using dataclasses over a normal class for reasons of general efficiency (boilerplate reduction, useful dunder methods, data-comparative compatible representation of objects). Cards require the `rank: Rank` parameter and either the `suit: Suit` or `color: Color` parameter before attempting the `__post_init__` setup function: If the rank equals `Ranks.JOKER`, it checks if `color` is populated and proceeds to generate a Joker Card if True. Otherwise, the function generates the Card's values based on the Rank and Suit Enums, disregarding erroneous Color assignments by overriding `color` with the related `Suits.color` value.

This organization of Enum values and a dataclass-based Card construction allows for flexibility of use within traditional and custom games in our terminal-based environment:
- Custom collections of `Card`s have a clean dataclass-based Object to use for indexing, comparing, copying, moving, etc.,
- Each Enum can be extended with custom values, such as additional `Ranks` or `Suits` or even `Colors`, without breaking comparative operations or visual state,
- Base `Card` objects don't track game-specific rules such as unique point values or pairing restrictions, letting the programmer more efficiently handle loops and custom evaluations according to each game's ruleset.
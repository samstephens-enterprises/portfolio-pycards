"""
This module defines the characteristics of playing cards using Enums and a Dataclass so they can be strictly typed and referenced by other modules.
"""
from enum import Enum, IntEnum
from dataclasses import dataclass, field


class Colors(tuple[int], Enum):
    """
    Common card decks have two colors, Red and Black.
    Represented as RGB tuples.
    """
    RED = (255, 0, 0)
    BLACK = (0, 0, 0)


class Suits(str, Enum):
    """
    Common card decks have four suits: Hearts, Diamonds, Clubs, Spades.
    The values use standard Unicode characters.
    """
    HEARTS = "♥"
    DIAMONDS = "♦"
    SPADES = "♠"
    CLUBS = "♣"

    @property
    def color(self) -> Colors:
        """
        Hearts and Diamonds are the color Red; Spades and Clubs are the color Black.
        Cards assign their .color property by checking the Suits.color.
        """
        if self in (Suits.HEARTS, Suits.DIAMONDS):
            return Colors.RED
        return Colors.BLACK


class Ranks(IntEnum):
    """
    Jokers are declared as a rank of 0 because they are either unused or most commonly used as wild or special cards, where they are either substituted for a different Card or have a special rule apply.
    Aces are declared twice, to reflect their differing value assignments based on common game rules.
    """
    JOKER = 0
    ACE_LOW = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13
    ACE_HIGH = 14

    @property
    def char(self) -> str:
        # Ranks 2 through 9 are numeric.
        if 2 <= self.value <= 9:
            return str(self.value)
        # All other ranks (Joker, Aces, T, J, Q, K) are represented by their first letter.
        return self.name[0]

    @property
    def string(self) -> str:
        if self in (Ranks.ACE_LOW, Ranks.ACE_HIGH):
            return self.name.split("_")[0].capitalize()
        return self.name.capitalize()


@dataclass
class Card:
    """
    Standard Playing Card object. Strictly requires a numeric Rank and a standard Suit.
    Color is optional for standard cards, as it is inferred from the Suit.
    Jokers require a Color but no Suit.
    """
    rank: Ranks
    suit: Suits | None = None
    color: Colors | None = None
    name: str = field(init=False)
    id: str = field(init=False)
    faceup: bool = field(default=False)

    def __post_init__(self) -> None:
        """
        Validates card state and sets derived fields after initialization.
        """
        # --- Validation ---
        if self.rank == Ranks.JOKER:
            if self.suit is not None:
                raise ValueError("Jokers must not have a Suit!!")
            if self.color is None:
                raise ValueError("Jokers must have a Color!!")
        else: # For all other ranks
            if self.suit is None:
                raise ValueError("Non-Joker cards must have a Suit!!")
            # Since at this point we know the Card is not a Joker, we can ignore any set color variable and inherit the color from the Suits assignment
            self.color = self.suit.color


        # --- Derived Fields ---
        self.name = self._set_name()
        self.id = self._set_id()

    @property
    def value(self) -> int:
        return self.rank.value

    def __str__(self) -> str:
        bg_color = "\033[48;2;255;255;255m"  # White background
        reset = "\033[0m"

        if not self.faceup:
            return f"{bg_color}??{reset}"

        # Assert that color is not None, satisfying the language server.
        # This is guaranteed by the logic in __post_init__.
        assert self.color is not None
        r, g, b = self.color.value
        fg_color = f"\033[38;2;{r};{g};{b}m"

        if self.rank is Ranks.JOKER:
            inner_text = self.id
        else:
            # Assert that suit is not None for non-Joker cards.
            assert self.suit is not None
            inner_text = f"{self.rank.char}{self.suit.value}"

        return f"{bg_color}{fg_color}{inner_text}{reset}"

    def _set_name(self) -> str:
        if self.rank is Ranks.JOKER:
            assert self.color is not None
            return f"{self.color.name.capitalize()} {self.rank.name.capitalize()}"
        else:
            assert self.suit is not None
            return f"{self.rank.string} of {self.suit.name.capitalize()}"

    def _set_id(self) -> str:
        if self.rank is Ranks.JOKER:
            assert self.color is not None
            return f"{self.color.name[0]}{self.rank.char}"
        else:
            assert self.suit is not None
            return f"{self.rank.char}{self.suit.name[0]}"

    def flip(self) -> None:
        self.faceup = not self.faceup

import random
from collections import UserList
from pycards.cards import Card, Suits, Colors, Ranks

class Stack(UserList):
    """
    A Stack is a controlled collection of Card objects.
    Inheriting from collections.UserList gives us all standard list behaviors
    for free, while allowing us to add card-specific game logic.
    """

    def __str__(self) -> str:
        if not self.data:
            return "[__]"
        return f"[{' '.join([str(card) for card in self.data])}]"


    def push_card(self, card: Card, index: int | None = None) -> None:
        """Adds a Card to the Stack. If index provided, inserts at position."""
        if index is not None:
            self.insert(index, card)
        else:
            self.append(card)


    def pop_card(self, target: Card | int | None = None) -> Card:
        """
        Removes and returns a Card from the Stack.
        """
        if target is None:
            return self.pop()
        elif isinstance(target, Card):
            return self.pop(self.index(target))
        else:
            return self.pop(target)


    def push_stack(self, stack: Stack, index: Card | int | None = None) -> None:
        """
        Pushes an entire Stack of cards into this Stack.
        """
        if index is not None:
            if isinstance(index, Card):
                index = self.index(index)
            self[index:index] = stack # Uses standard list slice insertion
        else:
            self.extend(stack)

    # --- Complex Card Logic ---

    def pop_stack(self, base_target: Card | int, amount: int | None = None) -> Stack:
        """
        Pops a new Stack of cards starting from a base target.
        If amount is specified, pops that many cards.
        If amount is None, pops all cards from the base_target to the end of the stack.

        Args:
            base_target: The starting card or index from which to pop.
            amount: The number of cards to pop. If None, pops to the end.

        Returns:
            A new Stack containing the popped cards.

        Raises:
            ValueError: If amount is negative or the pop operation is out of bounds.
            IndexError: If the card specified in base_target is not found or index is invalid.
        """
        start_index: int = self.index(base_target) if isinstance(base_target, Card) else base_target

        if not 0 <= start_index < len(self):
            raise IndexError(f"Start index {start_index} is out of bounds for Stack of size {len(self)}.")

        if amount is None:
            # Pop from start_index to the end
            popped_slice = slice(start_index, len(self))
        else:
            if amount < 0:
                raise ValueError("Cannot pop a negative amount of cards.")
            if amount == 0:
                return Stack()

            end_index: int = start_index + amount
            if end_index > len(self):
                raise ValueError(
                    f"Cannot pop {amount} cards from index {start_index}; operation is out of bounds."
                )
            popped_slice = slice(start_index, end_index)

        popped_cards = Stack(self[popped_slice])
        del self[popped_slice]
        return popped_cards


    def pop_random(self) -> Card:
        """
        Pops and returns a random card from anywhere within the Stack.
        """
        if not self.data:
            raise IndexError("Cannot pop from an empty stack.")
        return self.pop(random.randrange(len(self)))


    def shuffle(self) -> None:
        """Uses 'random' package to shuffle order of Cards within the Stack."""
        random.shuffle(self.data)


class Deck(Stack):
    """
    Manages creating a complete set of Card objects. Inherits from Stack,
    meaning a Deck inherently knows how to shuffle, pop (deal), and push (return).
    Automatically handles flipping cards face-up when popped, and face-down when pushed.
    """
    def __init__(self, ace_high: bool = False, jokers: bool = False) -> None:
        super().__init__()
        print(f"Initializing new Deck with parameters {ace_high=}, {jokers=}...")

        start_rank: int = Ranks.TWO.value if ace_high else Ranks.ACE_LOW.value
        end_rank: int = Ranks.ACE_HIGH.value if ace_high else Ranks.KING.value

        card_list = [
            Card(rank=Ranks(rank), suit=suit, color=None)
            for suit in Suits
            for rank in range(start_rank, end_rank + 1)
        ]

        if jokers:
            card_list.extend([Card(rank=Ranks.JOKER, suit=None, color=c) for c in Colors])

        self.data.extend(card_list)
        self.shuffle()

    def __str__(self) -> str:
        """
        Returns a visual representation of the Deck based on the number of cards remaining.
        """
        card_back = "\U0001f0a0"

        if len(self) >= 2:
            return f"[{card_back}{card_back}]"
        elif len(self) == 1:
            return f"[{card_back}_]"
        else:
            return super().__str__()

    @staticmethod
    def _ensure_face_down(card: Card) -> None:
        """Utility method to guarantee a card is face-down when entering the Deck."""
        if card.faceup:
            card.flip()

    @staticmethod
    def _ensure_face_up(card: Card) -> Card:
        """Utility method to guarantee a card is face-up when leaving the Deck."""
        if not card.faceup:
            card.flip()
        return card

    # --- Overridden Stack Methods for Deck Enforced State ---


    def pop_card(self, target: Card | int | None = None) -> Card:
        """
        Pops either specified Card, or Card at specified Index, else pops last/ending Card in container Stack.
        """
        popped_card: Card = super().pop_card(target)
        return self._ensure_face_up(popped_card)


    def pop_stack(self, base_target: Card | int, amount: int | None = None) -> Stack:
        """
        Pops a specific amount of cards from the top of the Deck, ensuring they are all face-up.
        If an amount is provided, pops that many from the top,
        otherwise falls back to Stack implementation.
        """
        popped_stack = super().pop_stack(base_target=base_target, amount=amount)
        for card in popped_stack:
            self._ensure_face_up(card)
        return popped_stack


    def pop_random(self) -> Card:
        popped_card = super().pop_random()
        return self._ensure_face_up(popped_card)


    def push_card(self, card: Card, index: int | None = None, shuffle: bool = True) -> None:
        """
        Pushes a Card either to the specified index or to the top of the container Stack.
        """
        self._ensure_face_down(card)
        super().push_card(card, index)
        if shuffle:
            self.shuffle()


    def push_stack(self, stack: 'Stack', index: Card | int | None = None, shuffle: bool = True) -> None:
        """
        Takes a Stack of Cards, flips them all face-down, merges them into the Deck.
        Shuffles by default.
        """
        for card in stack:
            self._ensure_face_down(card)

        super().push_stack(stack, index)

        if shuffle:
            self.shuffle()

# The game of Solitaire

from src.pycards.cards import Card, Suits, Ranks
from src.pycards.deck import Deck, Stack
from src.pycards.display import DisplayManager


def is_move_valid(moving_card: Card, source_pile: Stack, target_pile: Stack, destination_type: str) -> tuple[bool, str]:
    """
    Determines if the moving_card can be placed onto the target_pile based on the destination type.
    Returns a tuple of (bool, str) indicating success and providing a reason for failure.
    """
    # Rule Set A: Moving to Foundation
    if destination_type == "F":
        is_stack_move = len(source_pile[source_pile.index(moving_card):]) > 1
        if is_stack_move:
            return False, "Only single cards can be moved to the foundation."

        if not target_pile:
            if moving_card.rank == Ranks.ACE_LOW:
                return True, ""
            else:
                return False, "Only Aces can be placed on an empty foundation."

        top_card = target_pile[-1]
        if moving_card.suit != top_card.suit:
            return False, "Cards must have the same suit as the foundation pile."
        if moving_card.rank.value != top_card.rank.value + 1:
            return False, "Card must be one rank higher than the foundation's top card."
        return True, ""

    # Rule Set B: Moving to Tableau
    if destination_type.isdigit():
        if not target_pile:
            if moving_card.rank == Ranks.KING:
                return True, ""
            else:
                return False, "Only Kings can be placed on an empty tableau pile."

        top_card = target_pile[-1]
        if moving_card.color == top_card.color:
            return False, "Card color must be different from the target card's color."
        if moving_card.rank.value != top_card.rank.value - 1:
            return False, "Card must be one rank lower than the target card."
        return True, ""
    return False, "Invalid destination type specified."


class Solitaire:
    def __init__(self, display_mgr: DisplayManager) -> None:
        """
        Manages game rules and state
        """
        self.display = display_mgr
        self.moves_made: int = 0

        self.tableau: list[Stack] = []
        self.foundation: dict[Suits, Stack] = {}
        self.waste: Stack = Stack()
        self.deck: Deck = Deck(ace_high=False, jokers=False)

        # Initialize Foundation using the Suits enum
        for suit in Suits:
            self.foundation[suit] = Stack()

        # Initialize seven Tableau piles
        for i in range(7): # Create 7 piles
            self.tableau.append(Stack())
            for j in range(i + 1): # Deal i+1 cards to the current pile
                card = self.deck.pop_card() # Deals a card. Deck automatically flips it face-up.
                if j < i: # If it's NOT the last card of the pile, flip it face-down
                    card.flip()
                self.tableau[i].append(card)


    def generate_field_lines(self) -> list[str]:
        """
        Generates the current state of the game as a list of formatted strings
        to be sent to the DisplayManager, ensuring proper grid alignment.
        """
        lines = []

        # Top Row: Deck, Waste, Spacer, Foundations
        deck_str = str(self.deck)
        waste_str = f"[{str(self.waste[-1])}]" if self.waste else "[__]"
        found_strs = [f"[{str(pile[-1])}]" if pile else f"[__]" for pile in self.foundation.values()]

        lines.append(f"Deck: {deck_str} | Waste: {waste_str}\n")
        lines.append(f"Foundations: {' '.join(found_strs)}")
        lines.append("-" * 50)

        # Tableau - Displayed horizontally
        for i, pile in enumerate(self.tableau):
            pile_str = str(pile) if pile else "[__]"
            lines.append(f"Pile {i + 1}: {pile_str}")
            lines.append("") # Add a blank line for spacing

        return lines


    def check_win_condition(self) -> bool:
        """
        Checks if all foundation piles contain 13 cards (Kings are at the top).
        """
        for pile in self.foundation.values():
            if len(pile) != 13:
                return False
        return True


    def game_loop(self):
        """
        Engine entry point for the game loop
        """
        while True:
            # 1. Render Current Field State
            self.display.print_header("SOLITAIRE", {"Moves": self.moves_made})

            field_lines = self.generate_field_lines()
            self.display.render_field(field_lines)

            # 2. Check Win Condition
            if self.check_win_condition():
                print("\n🎉 Congratulations! All foundations completed. YOU WIN! 🎉")
                input("Press Enter to return to the Main Menu...")
                return

            # 3. User Prompt
            input_string = self.display.prompt_user_action("Enter move (e.g. 'TH 0', 'AS F') or D(raw) / Q(uit):")
            if not input_string:
                continue

            # 4. Parse Input
            if input_string == "D":
                self.deal_card()
                continue
            elif input_string == "Q":
                return

            split_string: list[str] = input_string.split()
            if len(split_string) != 2:
                self.display.display_error("Invalid input format. Expected 'CARD_ID DESTINATION'.")
                continue
            card_id, destination_str = split_string

            # 5. Search
            source_result: tuple[Card, Stack] | None = self.find_target_card(card_id)
            if source_result is None:
                self.display.display_error(f"Card '{card_id}' not found face-up or is not movable.")
                continue
            target_card, source_pile = source_result

            target_pile: Stack | None = self.find_target_pile(destination_str, target_card)
            if target_pile is None:
                self.display.display_error(f"Destination '{destination_str}' not recognized or invalid.")
                continue

            # 6. Validate & Execute
            is_valid, error_message = is_move_valid(target_card, source_pile, target_pile, destination_str)
            if is_valid:
                self.execute_move(source_pile, target_pile, target_card)
            else:
                self.display.display_error(error_message)


    def deal_card(self) -> None:
        if not self.deck:
            self.waste.reverse()
            self.deck.push_stack(self.waste, shuffle=False)
            self.waste.clear()
        else:
            self.waste.push_card(self.deck.pop_card())
        self.moves_made += 1


    def find_target_card(self, card_id: str) -> tuple[Card, Stack] | None:
        """
        Scans Waste, Foundation, and Tableau for a face-up card matching card_id.
        Returns the card and the pile it belongs to.
        """
        if self.waste and self.waste[-1].id == card_id:
            return self.waste[-1], self.waste

        for pile in self.foundation.values():
            if pile and pile[-1].id == card_id:
                return pile[-1], pile

        for pile in self.tableau:
            for card in pile:
                if card.faceup and card.id == card_id:
                    return card, pile

        return None


    def find_target_pile(self, dest_str: str, source_card: Card) -> Stack | None:
        """
        Interprets the user's destination string and returns the target Stack object.
        """
        if dest_str == "F":
            assert source_card.suit # Needed to avoid Joker-related attribute warnings
            return self.foundation[source_card.suit]

        if dest_str.isdigit() and 1 <= int(dest_str) <= 7:
            return self.tableau[int(dest_str) - 1]

        return None

    def execute_move(self, source_pile: Stack, target_pile: Stack, moving_card: Card) -> None:
        """
        Executes a validated move by popping a Stack from the source_pile (using moving_card as the base index) and extending it to the target_pile.
        """
        moving_stack = source_pile.pop_stack(base_target=moving_card)
        target_pile.extend(moving_stack)
        self.moves_made += 1

        if source_pile in self.tableau and source_pile and not source_pile[-1].faceup:
            # Reveal new top Card on recently sliced Tableau Stack.
            source_pile[-1].flip()

# Main driver for pycards project
import sys
from pathlib import Path

# Add the 'src' directory to the path so absolute imports using 'pycards' work,
# regardless of how the script is executed.
src_path = str(Path(__file__).resolve().parent.parent)
if src_path not in sys.path:
    sys.path.insert(0, src_path)

from pycards.display import DisplayManager, BOLD, BLUE, RESET
from pycards.games.solitaire import Solitaire


def main() -> None:
    """
    Main entry point for the PyCards application.
    """
    display_mgr = DisplayManager()

    while True:
        display_mgr.clear_screen()

        # Draw a nice main menu banner
        print(f"{BOLD}{BLUE}{'='*50}{RESET}")
        print(f"{BOLD}                 PyCards                 {RESET}")
        print(f"{BOLD}{BLUE}{'='*50}{RESET}")

        print("\nAvailable Games:")
        print("  1. Solitaire")
        print("  Q. Quit\n")

        choice = display_mgr.prompt_user_action("Select an option:")

        if choice == "1":
            # Directly start the game from the main loop
            display_mgr.clear_screen()
            print(f"{BOLD}--- New Solitaire Game ---{RESET}\n")
            game = Solitaire(display_mgr)
            game.game_loop()

        elif choice == "Q":
            display_mgr.clear_screen()
            print("Thanks for playing!")
            sys.exit(0)

        else:
            display_mgr.display_error("Invalid option selected.")


if __name__ == "__main__":
    main()

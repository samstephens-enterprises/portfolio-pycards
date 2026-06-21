# PyCards
Portfolio project demonstrating Python proficiency by representing playing cards and games as efficient Python objects and operations.

The project is split into two primary folders:
- `/src/`, containing the Python source code for PyCards. The program can be run by navigating to the subfolder `/src/pycards/` and running `main.py`.
- `/notebooks/`, containing Jupyter notebooks outlining key files and design concepts. Some of these notebooks are connected to `/src/pycards` and can be run interactively for ease of concept demonstration.

You can currently play the game of Solitaire interactively in the terminal; there are plans to add other single-player games such as Forty Thieves and Scoundrel.

---

## Project Origins
While researching coding examples of generating an array of unique items, I found that most examples using playing cards were presented as demonstrations simple for-in loops and list manipulation. Because of this, the representation of Cards within these examples most often utilized simple collections of rank names and suit names to generate 52 list values (cards: list\[str] = \["KING of HEARTS", "QUEEN of HEARTS",...]). Relatively few tutorials moved further into declaring cards as classes, to demonstrate generated Cards as "real objects" possessing varying comparable attributes.

This project aims to go deeper than other card-example tutorials: it incorporates all attributes native to real playing cards (such as the Face Up/Down concept) that are relevant to demonstrating programming logic within various card games. Games can be played within the terminal by using notation similar to chess pieces (KH = King of Hearts, 2S = Two of Spades, etc.) and specifying a Target Card and a Destination Card, Pile, or Move.

The overall goal of this project is to showcase utilizing Python methods and concepts as efficiently and intentionally as possible within the available functionality of the language. The core files `cards.py` and `deck.py` were designed to be usable and syntactically sound, with their functions easily adaptable to card-game logic.

---
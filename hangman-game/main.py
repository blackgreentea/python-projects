import os
import random
from colorama import Fore, Back, Style, init
import subprocess

init(autoreset=True)


def clear_screen():
    subprocess.run(["cls"] if os.name == "nt" else ["clear"], shell=(os.name == "nt"))


stages = [
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
]

logo = """ 
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \\ / _` | '_ \\ / _` | '_ ` _ \\ / _` | '_ \\ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\\__,_|_| |_|\\__, |_| |_| |_|\\__,_|_| |_|
                    __/ |                      
                   |___/    """

word_list = [
    "cowardly",
    "apologise",
    "remarkable",
    "deeply",
    "sink",
    "look",
    "coach",
    "bit",
    "ghost",
    "current",
    "automatic",
    "iron",
    "tedious",
    "spare",
    "green",
    "racial",
    "daffy",
    "abject",
    "silent",
    "guiltless",
    "balance",
    "swim",
    "sick",
    "blade",
    "pump",
    "didactic",
    "whine",
    "yard",
    "field",
    "quartz",
    "grotesque",
    "straw",
    "barbarous",
    "itch",
    "hot",
    "airplane",
    "cent",
    "vengeful",
    "deep",
    "tug",
    "board",
    "cheer",
    "chubby",
    "unlock",
    "book",
    "rerun",
    "options",
    "share",
    "coat",
    "cat",
    "rhetoric",
    "accessible",
    "architect",
    "experienced",
    "cover",
    "easy",
    "reproduction",
    "kettle",
    "cable",
    "minority",
    "extract",
    "ask",
    "advantage",
    "shoulder",
    "complete",
    "guide",
    "road",
    "violation",
    "jelly",
    "labour",
    "abstract",
    "domestic",
    "horn",
    "spot",
    "equal",
    "state",
    "entitlement",
    "meaning",
    "wilderness",
    "conviction",
    "reality",
    "herb",
    "forest",
    "passive",
    "safe",
    "summer",
    "resort",
    "greet",
    "space",
    "electron",
    "remind",
    "assumption",
    "conscience",
    "pill",
    "railroad",
    "threaten",
    "stick",
    "fairy",
    "apple",
    "twenty",
    "one",
    "pilots",
]


def play_hangman():
    clear_screen()
    print(logo)

    chosen_word = random.choice(word_list)
    display = ["_"] * len(chosen_word)
    guessed_letters = []
    tries = 6
    mistakes = 0
    end_of_game = False

    print(" ".join(display))

    while not end_of_game:
        guess = input(Fore.RED + "\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print(f"You've already guessed '{guess}'. Try another letter.")
            continue

        guessed_letters.append(guess)

        if guess in chosen_word:
            for i in range(len(chosen_word)):
                if chosen_word[i] == guess:
                    display[i] = guess
        else:
            mistakes += 1
            print(stages[tries - mistakes])
            print(f"Wrong guess! You have {tries - mistakes} attempts left.")

        print(" ".join(display))

        if "_" not in display:
            end_of_game = True
            print(Back.GREEN + "\n Congratulations! You guessed the word and survived! You went through the scorch")

        elif mistakes >= tries:
            end_of_game = True
            print(Style.DIM + f"\n HAHHAHAHAHAHHA. LOSER. Game over! The word was '{chosen_word}'.")


if __name__ == "__main__":
    play_hangman()

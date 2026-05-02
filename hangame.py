import random
from typing import List, Set


class HangmanGame:
    def __init__(self):
        self.WORD_LIST: List[str] = [ "python", "developer", "algorithm", "interface", "database" ]
       
        self.MAX_ATTEMPTS: int = 6
        self.current_word: str = self._select_word()
        self.guessed_letters: Set[str] = set()
        self.attempts_left: int = self.MAX_ATTEMPTS

    def _select_word(self) -> str:
        """Select random word from list"""
        return random.choice(self.WORD_LIST).lower()

    def _display_word(self) -> str:
        """Display word with guessed letters hidden"""
        return " ".join([letter if letter in self.guessed_letters else "_" for letter in self.current_word]
        )

    def _handle_guess(self, guess: str) -> bool:
        """Handle user guess logic"""
        if guess in self.guessed_letters:
            print(" Already guessed!")
            return False

        self.guessed_letters.add(guess)

        if guess not in self.current_word:
            self.attempts_left -= 1
            print(" Wrong guess!")
            return False
        else:
            print(" Correct guess!")
            return True

    def is_won(self) -> bool:
        return all(letter in self.guessed_letters for letter in self.current_word)

    def is_lost(self) -> bool:
        return self.attempts_left <= 0

    def play(self):
        print(" Welcome to Hangman Game!")

        while not self.is_won() and not self.is_lost():
            print("\nWord:", self._display_word())
            print(f" Attempts Left: {self.attempts_left}")

            guess = input(" Enter a letter: ").lower()

            if len(guess) != 1 or not guess.isalpha():
                print(" Enter a single valid letter!")
                continue

            self._handle_guess(guess)

        if self.is_won():
            print(f"\n You Won! Word was: {self.current_word}")
        else:
            print(f"\n Game Over! Word was: {self.current_word}")


if __name__ == "__main__":
    game = HangmanGame()
    game.play()
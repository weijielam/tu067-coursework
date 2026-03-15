"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2

Hangman:
Class representation of Hangman game
"""

import random

class Hangman:

    def __init__(self, word_list):
        self.word_list = word_list
        self.secret_word = random.choice(self.word_list)
        self.secret_word_length = len(self.secret_word)
        self.lives_remaining = 9
        self.guessed_words = ["_" for _ in self.secret_word]
        self.guessed_letters = set()

    def play(self):
        # Play game until no lives remaining or else word guessed correctly
        while (self.lives_remaining > 0 and "_" in self.guessed_words):
            print("The word is {}. ({} characters)".format(' '.join(self.guessed_words), self.secret_word_length))
            guess = input("Enter a letter: ").lower()
            
            # Guess is not a letter or more than 1 letter
            if not (guess.isalpha() and len(guess) == 1):
                print("Enter a valid single letter.")
                continue

            # Letter already guessed 
            if (guess in self.guessed_letters):
                print("Letter already guessed. Try again.")
                continue

            self.guessed_letters.add(guess)

            # Guess is in secret word
            if (guess in self.secret_word):
                print("Letter is correct!")
                # Display letter in guessed word
                for index, letter in enumerate(self.secret_word):
                    if letter == guess:
                        self.guessed_words[index] = guess
            else:
                self.lives_remaining -= 1
                print("Guess is wrong. {} lives remaining.".format(self.lives_remaining))

        # Game finished
        if "_" not in self.guessed_words:
            print(f"Congratulations! You guessed the word: {self.secret_word}")
        else:
            print(f"Game Over! The word was: {self.secret_word}")

    def validate_word_string(word_string):
        # Check if word_string is empty
        if not word_string.strip():
            print("ERROR. INPUT cannot be empty")
            return False

        # Split string into words
        word_list = word_string.split()

        # Iterate through each word in the list
        for word in word_list:
            # Check if word contains non alphabet characters
            if (not word.isalpha()):
                print("ERROR. Word '{}' is invalid.".format(word))
                return False

        # Words are all valid (i.e. have only alphabet characters)
        return True

if __name__ == "__main__":
    word_string = input("Enter word list (space separated): ")
    
    # Validate word_string entered by user
    if (Hangman.validate_word_string(word_string)):
        word_list = word_string.split()

        # Use list comprehension to convert words to lowercase
        word_list = [word.lower() for word in word_list]

        # Initiate instance of Hangman game using word list and start game
        hangman = Hangman(word_list)
        hangman.play()

    else:
        print("Invalid word string, exiting program.")
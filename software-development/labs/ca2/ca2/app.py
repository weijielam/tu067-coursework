"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2

Program Description:
Write a programme that con/nuously displays a menu to the user, giving them
a choice to do the following:
1. Rock, Paper, Scissors, Lizard, Spock
2. Play Hangman
3. Exit

Pseudocode:
- Use loop to prompt user to select options to play hangman or rpsls, or exit
- Separate instance for respective game created and game is started 
"""

import os
from hangman import Hangman
from rpsls import Rpsls

# Command line helper function to clear screen
def cls():
    os.system('cls' if os.name=='nt' else 'clear')

if __name__ == "__main__":
    # Start program
    while (True):
        # Prompt user for CLI input
        print("(1) RPSLS | (2) Hangman | (3) Quit Application")
        cli_option = str(input("Enter option: "))

        # Clear command line
        cls()

        # Play Rock Paper Scissors Lizard Spock
        if (cli_option == "1"):
            print("Rock Paper Scissors Lizard Spock")
            rpsls = Rpsls()
            rpsls.play()


        # Play Hangman
        elif (cli_option == "2"):
            print("Hangman")
            word_string = input("Enter word list: ")
            
            if(Hangman.validate_word_string(word_string)):
                word_list = word_string.split()            

                # Use list comprehension to convert words to lowercase
                word_list = [word.lower() for word in word_list]

                # Initiate instance of Hangman game using word list and start game
                hangman = Hangman(word_list)
                hangman.play()

        # Quit Application / Exit Loop
        elif (cli_option == "3"):
            print("Goodbye!")
            break

        # Invalid input. User will be prompted again.
        else:
            print("INVALID OPTION")

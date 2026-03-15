"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2

Class representation of Rock, Paper, Scissors, Lizard, Spock game
"""

class Rpsls:
    # Valid choices for a player
    CHOICES = ["rock", "paper", "scissors", "lizard", "spock"]

    # Matchup implementation i.e. what wins against what
    MATCHUPS = {
        "spock": {
            "scissors": "smashes",
            "rock": "vaporizes"
        },
        "scissors": {
            "lizard": "decapitates",
            "paper": "cuts"
        },
        "paper": {
            "rock": "covers",
            "spock": "disproves"
        },
        "rock": {
            "scissors": "crushes", 
            "lizard": "crushes"
        },
        "lizard": {
            "spock": "poisons",
            "paper": "eats"
        }
    }

    def __init__(self):
        self.player_01_score = 0
        self.player_02_score = 0

    def validate_choice(self, choice):
        # Check if user selected choice is valid
        return choice.lower() in self.CHOICES

    def determine_winner(self, player_01_choice, player_02_choice):
        # Players choose same option
        if player_01_choice == player_02_choice:
            return "tie", None
        # Player 01 wins matchup
        elif player_02_choice in self.MATCHUPS.get(player_01_choice, {}):
            reason = f"{player_01_choice} {self.MATCHUPS[player_01_choice][player_02_choice]} {player_02_choice}"
            return "player_01", reason
        # Player 02 wins matchup
        else:
            reason = f"{player_02_choice} {self.MATCHUPS[player_02_choice][player_01_choice]} {player_01_choice}"
            return "player_02", reason

    def play(self):
        rounds = 0

        # Loop until 5 rounds are played
        while (rounds < 5):
            print("Round {}: ".format(rounds))

            # Get input from Players (convert to lowercase)
            player_01_choice = input("Player 1, enter your choice (rock, paper, scissors, lizard, spock): ").lower()
            player_02_choice = input("Player 2, enter your choice (rock, paper, scissors, lizard, spock): ").lower()

            # Player(s) enter invalid choice
            if not (self.validate_choice(player_01_choice) and self.validate_choice(player_02_choice)):
                print("Invalid choice! Please choose one of the following: rock, paper, scissors, lizard, spock.")
                continue

            # Return winner and reason from matchup
            winner, reason = self.determine_winner(player_01_choice, player_02_choice)

            # Calculate score after round
            if winner == "player_01":
                self.player_01_score += 1
                print(f"Player 1 wins this round! ({reason})")
            elif winner == "player_02":
                self.player_02_score += 1
                print(f"Player 2 wins this round! ({reason})")
            else:
                print(f"It's a tie this round! Both chose {player_01_choice}.")

            rounds += 1

            # Check if either player has won the game
            if (self.player_01_score == 3):
                print("Player 1 wins the game!")
                break
            elif (self.player_02_score == 3):
                print("Player 2 wins the game!")
                break

        # Check score after 5 rounds and determine winner (or draw)
        if self.player_01_score < 3 and self.player_02_score < 3:
            print(f"Player 1: {self.player_01_score}, Player 2: {self.player_02_score}")
            if (self.player_01_score > self.player_02_score):
                print("Player 1 wins the game!")
            elif (self.player_02_score > self.player_01_score):
                print("Player 2 wins the game!")
            else:
                print("The game is a draw. Both players have equal scores.")


if __name__ == "__main__":
    # Create instance of Rpsls game and start Game
    rpsls = Rpsls()
    rpsls.play()

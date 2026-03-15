"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 9
- Exercise: 1

Program Description: 
Write a program that allows the user to enter the last names of five candidates in a local election
and the votes received by each candidate. The program should then output each candidate’s name,
the votes received by that candidate and the percentage of the total votes received by the
candidate. Your program should also output the winner of the election, the person with the least
votes and the average amount of votes:
"""

if __name__ == "__main__":
    candidates = []
    votes = []

    # User input
    for i in range(5):
        last_name = input("Enter last name of candidate {}: ".format(i+1))
        votes_received = int(input("Enter votes received by {}: ".format(last_name)))
        candidates.append(last_name)
        votes.append(votes_received)

    total_votes = sum(votes)

    # Print Results
    print("Candidate | Votes Received | Percentage of Total Votes")

    for i in range(5):
        percent = (votes[i] / total_votes) * 100
        print("{} | {} | {:.2f}%".format(candidates[i], votes[i], percent))

    average_votes = total_votes / len(votes)
    max_index = votes.index(max(votes))
    min_index = votes.index(min(votes))

    print("Total: {}".format(total_votes))
    print("Average: {}".format(average_votes))
    print("Winner: {}".format(candidates[max_index]))
    print("Lowest Votes: {}".format(candidates[min_index]))

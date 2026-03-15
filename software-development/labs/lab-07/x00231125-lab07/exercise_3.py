"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 7
- Exercise: 3

Program Description: 
Write a program that takes in two items. A sentence from a user and a single 
character. You must include validation that if the user does not enter a single 
character, they are repeatedly asked for a single character until one is entered. 
Then count the number of times the character appears in the sentence, ignore 
case. 

""" 
def count_instance_of_char_in_sentence(sentence, search_char):
    count = 0
    for char in sentence:
        if (char == search_char):
            count += 1
    return count

def input_char():
    while (True):
        char = str(input("Enter character: "))
        if len(char) == 1:
            return char
        else:
            print("Please enter a single character.")


if __name__ == "__main__":
    sentence = str(input("Enter Sentence: "))
    search_char = input_char()
    print("Character appears {} times".format(count_instance_of_char_in_sentence(sentence, search_char)))
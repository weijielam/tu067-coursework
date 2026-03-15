"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 6
- Exercise: 5

Program Description: 
Write a program that asks the user to enter a String. Calculate and count the number of 
spaces in the String entered. Print the number of spaces. 
Based on the number of spaces print the word count for that sentence (you can assume that 
the sentence is entered correctly follows usual format for an English sentence). 

Other Information:
Sample String:
"The Quick Brown Fox Jumps Over The Lazy Hen."
8 spaces, 9 words
If we base the word count on how many spaces there are in correctly formatted English sentence
number_of_words = number_of_spaces + 1
""" 

def number_of_spaces_in_string(string):
    number_of_spaces = 0
    for char in string:
        if (char == " "):
            number_of_spaces += 1
    return number_of_spaces

if __name__ == "__main__":
    input_string = str(input("Input in string: "))
    number_of_spaces = number_of_spaces_in_string(input_string)
    word_count = number_of_spaces + 1
    print("Word count: {}".format(word_count))
class TextTools:

    @staticmethod
    def vowel_counter(text_in):
        vowels = ['a','e','i','o','u']
        vowel_counter = 0
        for letter in text_in:
            if letter.lower() in vowels:
                vowel_counter += 1
        return vowel_counter

    @staticmethod
    def word_counter(text_in):
        words = text_in.split()
        return len(words)


text = input("Please enter a string: ")
vowel_count =  TextTools.vowel_counter(text)
print(f"There are {vowel_count} vowel(s).")
number_of_spaces = TextTools.word_counter(text)
print(f"There are {number_of_spaces} words(s).")
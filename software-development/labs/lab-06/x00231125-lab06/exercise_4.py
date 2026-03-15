"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 6
- Exercise: 4

Program Description: 
Write a currency conversion program that first asks the user to type in today's price (rate) of
one euro in Japanese Yen, i.e. the yen rate (approximately 131.96 yen).
The program should then ask the user to input a euro amount and while the euro amount
entered is not 0 the loop should convert the euro amount to the Japanese yen equivalent
and print the yen value for each. The loop will continue to read in another euro amount and
convert it until the user enters 0 as the euro amount.

""" 
EURO_IN_YEN = 131.96

def convert_euro_to_yen(euro):
    return (euro * EURO_IN_YEN)

if __name__ == "__main__":
    continue_loop = True
    while (continue_loop):
        euro = round(float(input("Enter amount in euro: ")), 2)
        if (euro == 0):
            continue_loop = False
            print("EXIT")
        else:
            yen = round(convert_euro_to_yen(euro), 2)
            print(yen)
     
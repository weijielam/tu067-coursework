"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 8
- Exercise: 2

Program Description: 
Design and develop a program takes in a user-entered amount of rows, (in the below
example 5) and draws the following asterisks shape / pattern:
(USE NESTED LOOP_)

Algorithm
for (i = 1; i < number + 1; i++) {
    line_to_print = ""
    for (j = 0; j < i; j++) {
        line_to_print = line_to_print + "*"
    }
    print(line_to_print)
}

"""
def print_pattern(number_of_rows):
    PATTERN_TO_APPEND = "*"
    for i in range(1, number_of_rows + 1):
        line_to_print = ""  # init string
        for j in range(i):
            line_to_print = line_to_print + PATTERN_TO_APPEND
        print(line_to_print)

if __name__ == "__main__":
    rows = int(input("Enter number of rows: "))
    if(rows >= 0):
        print_pattern(rows)
    else:
        print("ERROR. INVALID NUMBER OF ROWS")
    
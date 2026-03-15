"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 8
- Exercise: 3

Program Description: 
A college department has 3 research assistants. The department requires a program that
tracks hours worked for a week by the research assistants. The number of hours per day
(from a working week of 5) of research work performed by each research assistant is to be
entered. Assume that the hours entered are correct and the hours worked are within the
permitted ranges.
You are required to design and develop a program which calculates and displays the total
number of hours worked for each research assistant in the week.
The program should also report the number of research assistants whose average number
of hours per day is above 6. This result should be printed at the end of the program.

""" 
def track_hours():
    NUMBER_OF_ASSISTANTS = 3
    WORKING_DAYS_PER_WEEK = 5
    STANDARD_WORKING_HOURS = 6
    assistants_above_average_hours = 0
    
    # loop through number of assistants
    for i in range(1, NUMBER_OF_ASSISTANTS + 1):
        hours_per_week = []
        # input hours worked
        for j in range(1, WORKING_DAYS_PER_WEEK + 1):
            hours = int(input("Enter number of hours worked by Assistant #{} on day {}: ".format(i,j)))
            hours_per_week.append(hours)

        # calculate total hours worked, average and determine if assistant average is above average (6)
        weekly_hours = sum(hours_per_week) 
        average = sum(hours_per_week)/WORKING_DAYS_PER_WEEK
        print("Assistant {} worked a total of {} hours averaging {} hours per day".format(i, weekly_hours, average))
        if average > STANDARD_WORKING_HOURS:
            assistants_above_average_hours += 1
    
    print("{} Assistants worked over the average hours per day".format(assistants_above_average_hours))

if __name__ == "__main__":
    track_hours()

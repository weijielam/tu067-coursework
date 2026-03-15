"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 9
- Exercise: 1

Program Description: 
Write a Python script that reads in the rainfall (in cm) amount for each day in a week into a List (7
days). The program should then calculate and output the total rainfall for the week and the average
rainfall.
In a separate loop, if on any day the rainfall exceeded 3.5cm a message indicating this should be
output to the user.

Problem Inputs:
- Rainfall Per Day: Float

Problem Outputs:
- Total Rainfall: Float
- Average Rainfall: Float

Algorithm:
- For loop to iterate through each day of the week
- Take in amt of rain from user input
- Append amt of rain to List
- Calculate Total Rainfall & Average Rainfall
- For loop to iterate through each rainfall amount recorded
- If value in index exceeds average (3.5cm), then 

Sample Inputs/Outputs:
[1,2,3,4,5,6,7]
Total rainfall this week: 28.0cm
Average rainfall per day: 4.0cm
Rain exceeded 4.0cm on day 4
Rain exceeded 5.0cm on day 5
Rain exceeded 6.0cm on day 6
Rain exceeded 7.0cm on day 7
"""

if __name__ == "__main__":
    LIMIT = 3.5
    DAYS_PER_WEEK = 7
    rainfall = []


    print("Enter in the rainfall (in cm) per day")
    for i in range(DAYS_PER_WEEK):
        amount_of_rain_in_day = float(input("Day {}: ".format(i+1)))
        rainfall.append(amount_of_rain_in_day)
    
    total_rainfall = sum(rainfall)
    average_rainfall = total_rainfall/DAYS_PER_WEEK

    print("Total rainfall this week: {}cm".format(total_rainfall))
    print("Average rainfall per day: {}cm".format(average_rainfall))

    for i, amount in enumerate(rainfall):
        if amount > LIMIT:
            print("Rain exceeded {}cm on day {}".format(amount, i+1))
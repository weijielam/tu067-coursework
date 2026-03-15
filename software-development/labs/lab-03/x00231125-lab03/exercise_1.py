"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 1

Program Description: 
Create a program to read values representing a time duration in hours, minutes, and
seconds, then print the equivalent total number of seconds.

Problem Inputs:
- Hours: Integer
- Minutes: Integer
- Seconds: Integer

Problem Outputs:
- Total Seconds: Integer

Algorithm:
- Take Hours, Minutes and Seconds as inputs from user
- Calculate the Total Seconds value following formula: 
    Total Seconds = (Hours * (3600)) + (Minutes * 60) + seconds
- Return Total Seconds

Other Information:
- N/A

Sample Inputs/Outputs:
- time_duration_in_seconds(0,0,0): 0
- fahrenheit_to_celsius(32): 0.0
- fahrenheit_to_celsius(98.6): 37.0
- fahrenheit_to_celsius(212): 100.0
"""

def time_duration_in_seconds(hours, minutes, seconds):
    MINUTES_PER_HOUR = 60
    SECONDS_PER_MINUTE = 60

    hours_in_seconds = hours * (MINUTES_PER_HOUR * SECONDS_PER_MINUTE)
    minutes_in_seconds = minutes * SECONDS_PER_MINUTE
    time_in_seconds = hours_in_seconds + minutes_in_seconds + seconds
    
    return time_in_seconds

if __name__ == "__main__":
    hours = int(input("Enter hours: "))
    minutes = int(input("Enter minutes: "))
    seconds = int(input("Enter seconds: "))
    time_in_seconds = time_duration_in_seconds(hours, minutes, seconds)
    print(time_in_seconds)

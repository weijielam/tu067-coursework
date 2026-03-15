"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 2

Program Description:
Write a program that reads a value representing a number of seconds. Print the equivalent
amount of time in hours, minutes, and seconds.

Problem Inputs:
- Seconds: Integer

Problem Outputs:
- Hours: Integer
- Minutes: Integer
- Seconds: Integer

Algorithm:
- Take Seconds as inputs from user
- Calculate the Hours, Minutes, Seconds value following formula: 
    Hours = Seconds // 3600
    Remainder Seconds = Seconds % 3600
    Minutes = Remainder Seconds // 60
    Seconds = Remainder Seconds % 60
- Return Total Seconds

Other Information:
- 

Sample Inputs/Outputs:
"""

def time_duration_in_hours_minutes_seconds(seconds):
    SECONDS_PER_HOUR = 3600
    SECONDS_PER_MINUTE = 60

    hours = seconds // SECONDS_PER_HOUR
    remainder_seconds = seconds % SECONDS_PER_HOUR    
    minutes = remainder_seconds // SECONDS_PER_MINUTE
    seconds = remainder_seconds % SECONDS_PER_MINUTE

    return {"hours": hours, "minutes": minutes, "seconds": seconds}

if __name__ == "__main__":
    seconds = int(input("Enter time duration in seconds: "))
    time_duration = time_duration_in_hours_minutes_seconds(seconds)
    print(time_duration)

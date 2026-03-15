# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 2
# - Question: 3
# Open the pima-indians data set (csv) as a 2D List. The third column is blood pressure and the
# second last column is age. For both the age and blood pressure display the minimum,
# maximum and average.
import csv

if __name__ == "__main__":
    # Initialize variables
    TEXT_FILE_NAME = "pima-indians.csv"
    ages = []
    blood_pressures = []

    # Iterate through each row in the file, and parse age and blood pressure
    with open(TEXT_FILE_NAME, "r") as file:
        dataset = list(csv.reader(file))
        for person in dataset:
            # Second last column
            age = float(person[-2])
            ages.append(age)
            # Third column
            blood_pressure = float(person[2])
            blood_pressures.append(blood_pressure)
    
    # Print out Blood Pressure and Age information
    print(f"""
          \t Blood Pressure
          \t Min: {min(blood_pressures)} 
          \t Max: {max(blood_pressures)}
          \t Avg: {sum(blood_pressures)/len(blood_pressures)} 
          """)

    print(f"""
        \t Age
        \t Min: {min(ages)} 
        \t Max: {max(ages)} 
        \t Avg: {sum(ages)/len(ages)}
        """)
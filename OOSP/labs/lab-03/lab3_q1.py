# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 3
# - Question: 1
#
# Open the pima-indians data set (csv) as a 2D List. 
# The data set has a major flaw. 
# The blood pressure has values of 0. 
# This is problematic as you cannot have a blood pressure of 0. 
# This means that it was not recorded, therefore missing. 
# This effects the average reading from question 3. 
# A solution to is as follows: 
#   Add up all the blood pressure values that are not zero and divide this number by the number of non-zero values. 
#   That is getting the average excluding zero’s.
#   Then create an updated csv file, called pimaNew.csv where you replace all of the zero values with the average found in part a.
# Test case:
#   Expected average blood pressure should be 72.4051841746248
 
import csv

# Initialize variables
BLOOD_PRESSURE_INDEX = 2
NEW_FILE_PATH = "pimaNew.csv"
TEXT_FILE_PATH = "pima-indians.csv"

# Open up CSV as a 2D array
def csv_to_2d_array(file_path):
    with open(file_path, "r") as file:
        dataset = list(csv.reader(file))
    return dataset

# Add up average of index column ignoring zero values 
def find_average_of_index_in_2d_array(array, index):
    sum = 0
    non_zero_numbers = 0
    
    for row in array:
        print(f'{row[index]} {type(row[index])}')
        if float(row[index]) != 0:
            non_zero_numbers += 1
            sum += float(row[index])
    return sum/non_zero_numbers

# Method to replace target value in array index column with replacement value 
def write_float_to_index_in_2d_array(array, index, target_value, replacement_value):    
    for row in array:
        if float(row[index]) == float(target_value):
            row[index] = replacement_value
    
# Write values from array to a CSV file
def create_csv_from_2d_array(array, new_file_path):
    with open(new_file_path, "w") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(array)

if __name__ == "__main__":
    # Load CSV to array
    pima_indians = csv_to_2d_array(TEXT_FILE_PATH)
    # Find non zero average
    non_zero_average = find_average_of_index_in_2d_array(pima_indians, BLOOD_PRESSURE_INDEX)
    # Replace zero values with non
    write_float_to_index_in_2d_array(pima_indians, BLOOD_PRESSURE_INDEX, 0, non_zero_average)
    create_csv_from_2d_array(pima_indians, NEW_FILE_PATH)
    
    
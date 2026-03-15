"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 6
- Exercise: 3

Program Description: 
Write a program that sums all the odd numbers between 1 and 20 inclusively and also sums
the even numbers between 1 and 20 in the same loop. Print both results. Desk check your
resulting answers.

""" 
def total_sum_of_numbers_between(floor, ceiling):
    odd_sum = 0
    even_sum = 0
    current_number = floor
    
    for number in range(floor, ceiling + 1):
        if (number % 2 == 0):
            even_sum += number
        else:
            odd_sum += number
        
    return {"odd_sum": odd_sum, "even_sum": even_sum}

if __name__ == "__main__":
    sums = total_sum_of_numbers_between(1, 20)
    print("odd_sum = {}".format(sums["odd_sum"]))
    print("even_sum = {}".format(sums["even_sum"]))
"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 9
- Exercise: 3

Program Description: 
You are required to design and code a program to analyse the performance of the salespeople of a
company.
For each salesperson, their name and value of their sales (in euro) are entered through the
keyboard. When all salespeople have been entered, the program is required to report the following
pieces of information:
• The name of the employee along with their sales
• The total sales earned by all the salespeople
• The maximum sales amount by any one salesperson
• The minimum sales amount by any one salesperson
• The average sales amount from all salesperson’s
The number of salespeople is not known in advance, and the user should enter this number at the
start of the program.
Hint, use two different Lists, one for the names and one for the sales.
As a first attempt, you may ignore the requirement to read in the salespersons name
"""

if __name__ == "__main__":
    number_of_sales_people = int(input("Enter number of salespeople: "))

    names = []
    sales = []
    if (number_of_sales_people >= 1):
        for i in range(number_of_sales_people):
            name = input("Enter name of salesperson {}: ".format(i+1))
            amount = float(input("Enter sales amount for {} (in euros): ".format(name)))
            names.append(name)
            sales.append(amount)

        print("Sales Information:")
        for i in range(number_of_sales_people):
            print("{}: €{sales:0.2f}".format(names[i], sales = sales[i]))

        min_sales = min(sales)
        max_sales = max(sales)
        total_sales = sum(sales)
        average_sales = total_sales / number_of_sales_people


        min_index = sales.index(min_sales)
        max_index = sales.index(max_sales)

        print("Total Sales: €{total_sales:.2f}".format(total_sales = total_sales))
        print("Max Sales: {top_performer} with €{max_sales:.2f}".format(top_performer=names[max_index], max_sales=max_sales))
        print("Min Sales: {bottom_performer} with €{min_sales:.2f}".format(bottom_performer=names[min_index], min_sales=min_sales))
        print("Average Sales: €{average_sales:.2f}".format(average_sales = average_sales))
    else:
        print("Invalid number of salespeople entered")


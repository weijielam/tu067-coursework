"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 5
- Exercise: 2

Program Description: 
Create a program that takes in the hours an employee works per week. The program should 
calculate the employees net pay for the week given the following criteria: 
- The standard working week is 39 hours.  
- The standard pay rate is €35 per hour.  
- The over-time pay rate is €50 euro for each additional hour.  
- No tax is paid if the yearly salary is between 0 – 18000 euro  
- 21% tax is paid if the yearly salary is over 18000 euro. (the percentage of tax is only 
calculated on the earnings within that tax range and on gross pay)The program should then 
print the following to the screen.  
- You may assume that the yearly tax brackets can be divided up evenly into weeks (assume 
that the employee gets the same gross pay per week). 

Problem Inputs:
- Hours Worked: Int

Problem Outputs:
- Hours Worked: Integer
- Standard pay amount: Float (round 2)
- Over-time pay amount: Float (round 2)
- Gross pay: Float (round 2)
- Net pay: Float (round 2)

Algorithm:
- Take hours_worked as input from user
- Check if hours_worked is negative value or 0 - return error message
- Else calculate area of circle and volume of sphere
- Return area of circle and volume of sphere

Other Information:
- Payment info returned as tuples.

"""

STANDARD_WORKING_WEEK_HOURS = 39
STANDARD_PAY_RATE = 35
OVERTIME_PAY_RATE = 50
TAX_RATE_LIMIT = 18000
TAX_RATE_PERCENT = 21
WEEKS_PER_YEAR = 52

def pay_information(hours_worked):
    # calculate standard & overtime hours for the week
    standard_hours = min(hours_worked, STANDARD_WORKING_WEEK_HOURS)
    overtime_hours = max(0, hours_worked - STANDARD_WORKING_WEEK_HOURS)

    # calculate standard & overtime pay (gross) for the week
    standard_pay_amount = standard_hours * STANDARD_PAY_RATE
    overtime_pay_amount = overtime_hours * OVERTIME_PAY_RATE

    # calculate overall gross pay for the week
    gross_pay = standard_pay_amount + overtime_pay_amount
    
    # calculate weekly tax limit
    weekly_tax_limit = TAX_RATE_LIMIT / WEEKS_PER_YEAR
    total_tax = 0
    
    # if gross pay for the week is more than the weekly tax limit, apply tax rate
    if gross_pay > weekly_tax_limit:
        taxable_income = gross_pay - weekly_tax_limit
        total_tax = taxable_income * (TAX_RATE_PERCENT/100)

    net_pay = gross_pay - total_tax

    return {
        "hours_worked": hours_worked,
        "standard_pay_amount": standard_pay_amount,
        "overtime_pay_amount": overtime_pay_amount,
        "gross_pay": gross_pay,
        "total_tax": total_tax,
        "net_pay": net_pay
    }

def payment_info_string(pay_information):
    print("""
        Hours worked: {hours_worked} \n 
        Standard pay amount: €{standard_pay_amount:.2f}  \n
        Over-time pay amount: €{overtime_pay_amount:.2f} \n
        Gross Pay: €{gross_pay:.2f} \n
        --------------------------------------------------------------- \n
        Total Tax: €{total_tax:.2f} \n
        --------------------------------------------------------------- \n
        Net Pay: €{net_pay:.2f}
    """
    .format(
        hours_worked=pay_information["hours_worked"], 
        standard_pay_amount=pay_information["standard_pay_amount"], 
        overtime_pay_amount=pay_information["overtime_pay_amount"], 
        gross_pay=pay_information["gross_pay"], 
        total_tax=pay_information["total_tax"], 
        net_pay=pay_information["net_pay"], ))

if __name__ == "__main__":
    hours_worked = int(input("Enter hours worked: "))
    result = pay_information(hours_worked)
    payment_info_string(result)

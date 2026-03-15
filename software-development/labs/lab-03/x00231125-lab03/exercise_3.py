from decimal import Decimal
"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 3

Program Description:
BigBurgers Ltd require a program to calculate their profit on hamburgers and chips each
day.
- A portion of chips cost the company 30p and sells at 75p.
- A hamburger costs 40p and sells at 95p.
- Input to the program is the number of hamburgers and the number of portions of
chips sold.
- Output is the profit on hamburgers, the profit on chips and the total profit.

Problem Inputs:
- Hamburgers Sold: Integer
- Chips Sold: Integer

Problem Outputs:
- Hamburger Profit: Float (Decimal)
- Chips Profit: Float (Decimal)
- Total Profit: Float (Decimal)

Algorithm:
- Take Hamburgers Sold, Chips Sold as inputs from user
- Calculate the Hamburger Profit, Chips Profit, Total Profit
    Hamburger Profit = Hamburgers Sold * (Hamburger Price - Hamburger Cost)
    Chips Profit = Chips Sold * (Chips Price - Chips Cost)
    Total Profit = Hamburger Profit + Chips Profit
- Return Hamburger Profit, Chips Profit and Total Profit

Other Information:
- Chips Profit, Hamburger Profit and Total Profit are returned as a tuple
- I chose to resolve floating-point rounding errors by using the round() function

Sample Inputs/Outputs:
profit_information(0, 0): {'chips_profit': 0.0, 'hamburger_profit': 0.0, 'total_profit': 0.0}
profit_information(0, 1): {'chips_profit': 0.0, 'hamburger_profit': 0.55, 'total_profit': 0.55}
profit_information(1, 0): {'chips_profit': 0.45, 'hamburger_profit': 0.0, 'total_profit': 0.45}
profit_information(1, 1): {'chips_profit': 0.45, 'hamburger_profit': 0.55, 'total_profit': 1.0}
"""

PORTION_CHIPS_COST = 0.30
PORTION_CHIPS_PRICE = 0.75
PORTION_HAMBURGER_COST = 0.40
PORTION_HAMBURGER_PRICE = 0.95

def profit(quantity, price, cost_to_make):
    return quantity * (price - cost_to_make)

def profit_chips(quantity):
    return(profit(quantity, PORTION_CHIPS_PRICE, PORTION_CHIPS_COST))

def profit_hamburger(quantity):
    return(profit(quantity, PORTION_HAMBURGER_PRICE, PORTION_HAMBURGER_COST))

def profit_information(chips_quantity, hamburger_quantity):
    chips_profit = profit_chips(chips_quantity)
    hamburger_profit = profit_hamburger(hamburger_quantity)
    total_profit = chips_profit + hamburger_profit
    return {
        "chips_profit": round(chips_profit, 2),
        "hamburger_profit": round(hamburger_profit, 2),
        "total_profit": round(total_profit, 2)
    }

if __name__ == "__main__":
    chips_quantity = int(input("Enter quantity of chips sold: "))
    hamburger_quantity = int(input("Enter quantity of hamburgers sold: "))
    print(profit_information(chips_quantity, hamburger_quantity))
# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 4
# - Question: 2
#
# Create a definition called “discount” that has two arguments. 
# The first argument is the RRP and is required
# The second argument is a percentage discount. 
# The second argument should have a default value of 0.00% 
#   if the user only enters one argument the required RRP.
# The definition should print the sale price which is defined by the following formaul
# salePrice = RRP(1 - discountPercentage as a decimal)

# discount = RRP(1 - discountPercentage as a decimal)
def discount(rrp, percentage=0.00):
    return rrp * (1 - (percentage/100))

if __name__ == "__main__":
    print(discount(100))
    print(discount(100,50))
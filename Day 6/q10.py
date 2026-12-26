# Electricity Bill Calculator
# Electricity Bill Calculator

unit = int(input("Enter units consumed: "))

if unit < 0:
    print("Invalid units")

elif unit <= 100:
    bill = unit * 5
    print("Electricity Bill: ₹", bill)

elif unit <= 200:
    bill = (100 * 5) + ((unit - 100) * 7)
    print("Electricity Bill: ₹", bill)

else:
    bill = (100 * 5) + (100 * 7) + ((unit - 200) * 10)
    print("Electricity Bill: ₹", bill)
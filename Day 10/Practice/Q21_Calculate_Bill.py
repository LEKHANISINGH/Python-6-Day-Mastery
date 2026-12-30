# Calculate Bill Using a Function

def calculate_bill(q, p, d=0):
    total = p * q
    dis_amount = total * (d / 100)
    return total - dis_amount

print(calculate_bill(100, 2))
print(calculate_bill(100, 2, 10))
    
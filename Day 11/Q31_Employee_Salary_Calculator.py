# Employee Salary Calculator
def salary(basic_salary,bonus=0,deduction=0):
    final = basic_salary + bonus - deduction
    return final

print(salary(300000, 50000, 33000))
print(salary(300000, 50000))
print(salary(300000))
# Keyword Arguments
print(salary(basic_salary=300000, deduction=33000, bonus=50000))
# Sum of Digits Using Function
def sum(num):
    sum = 0
    while(num>0):
        digit = num % 10
        sum += digit
        num = num//10
    return sum

print(sum(1234))

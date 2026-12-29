# # Sum of Digits
num = input("Enter a number: ")
n = len(num)

sum = 0

for i in range(0, n):
    sum += int(num[i])

print(sum)

# Move All Zeros to the End
numbers = [0, 1, 0, 3, 12, 0, 5, 8]

index = 0

for i in range(len(numbers)):
    if numbers[i] != 0:
        numbers[index] = numbers[i]
        index += 1

while index < len(numbers):
    numbers[index] = 0
    index += 1

print(numbers)
arr = [1, -2, 3, -4, 5, -6, 0]

negative = []
positive = []

for num in arr:
    if num < 0:
        negative.append(num)
    else:
        positive.append(num)

result = negative + positive
print("Updated array:", result)

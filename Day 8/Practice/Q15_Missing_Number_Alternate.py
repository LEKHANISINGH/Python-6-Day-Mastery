# Find the Missing Number

arr = [3, 0, 1]

n = len(arr)

total_sum = n * (n + 1) // 2

array_sum = 0

for num in arr:
    array_sum += num

missing = total_sum - array_sum

print("Missing Number:", missing)
arr = [1, 2, 4, 5, 6]

n = len(arr) + 1
total = n * (n + 1) // 2

arr_sum = 0
for num in arr:
    arr_sum += num

missing = total - arr_sum
print("Missing number:", missing)

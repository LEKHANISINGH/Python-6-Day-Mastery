# Majority Element
arr = [2, 2, 1, 1, 1, 2, 2]
# n= len(arr)
# freq = {}
# for num in arr:
#     freq[num] = freq.get(num, 0) + 1

# for key, value in freq.items():
#     if value > n//2:
#         print(key)
#         break



#  without hashmap

candidate = None
count = 0 
for num in arr:
    if count == 0:
        candidate = num

    if num == candidate:
        count += 1
    else:
        count -= 1

print("Majority Element:", candidate)
print("Final Count:", count)
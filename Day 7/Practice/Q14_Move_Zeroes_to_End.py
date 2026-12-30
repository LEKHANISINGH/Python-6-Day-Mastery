# Move All Zeros to the End
arr = [0, 1, 0, 3, 12]
n = len(arr)
left = 0 
right = 0
while(right<n):
    if(arr[right] != 0):
        temp = arr[left]
        arr[left] = arr[right]
        arr[right] = temp

        left += 1
    right += 1

print(arr)
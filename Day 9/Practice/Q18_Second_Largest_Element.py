# Find the Second Largest Element
arr = [9, 8, 7, 6, 5]
max = arr[0]
sec_largest = float('-inf')
for  i in range(1,len(arr)):
    if(arr[i]>max):
        max = arr[i]
    else:
        continue
    
for j in range(1,len(arr)):
     if(arr[j]>sec_largest and arr[j]!=max):
        sec_largest = arr[j]
print(sec_largest)

        
   

# Count Digits Using Function
def helper(num):
    count = 0 
    if num== 0:
        return 1
    while(num>0):
        digit = num % 10
        count += 1
        num = num//10
    return count

print(helper(0))
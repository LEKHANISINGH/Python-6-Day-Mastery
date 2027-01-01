# Palindrome Number Using Function
def palindrome(num):
    original = num
    rev = 0
    is_pallindrom = False
    while num>0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num//10
    if(original==rev):
        return True
    else:
        return False
print(palindrome(121))
print(palindrome(123))
print(palindrome(1221))
print(palindrome(10)) 

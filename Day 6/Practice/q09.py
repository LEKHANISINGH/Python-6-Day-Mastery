# Character Type Checker
char = input("enter a charcater:")
n = len(char)
if n==0 or n>1:
    print("Invalid")
else:
    if(char.isupper()):
        print("uppercase") # uppercase
    elif(char.islower()):
        print("lowercase") # lowercase
    elif(char.isdigit()):  # digit
        print("digit")  
    else:
        print("special character")   
                        
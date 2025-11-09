num = int(input("Enter a number:"))

if num>50:
    print("The number is greater than 50.")
    if num%2==0:
        print("and is Even too.")
    else:
        print("and is odd.")
else:
    print("The number is less than 50.")
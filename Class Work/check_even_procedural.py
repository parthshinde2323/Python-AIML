def checkEven(no):
    if no % 2 == 0:
        return True
    else:
        return False

no = int(input("Enter a number : "))
result = checkEven(no)
print("Even number." if result else "Odd number.")

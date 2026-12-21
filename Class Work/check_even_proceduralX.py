def checkEven(no):
    return (no%2 == 0)
no = int(input("Enter a number : "))
result = checkEven(no)
print("Even number." if result else "Odd number.")

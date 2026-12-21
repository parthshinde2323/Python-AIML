CheckEven = lambda no : (no%2==0)
no = int(input("Enter a number : "))
result = CheckEven(no)
print("Even number." if result else "Odd number.")

number = int(input("Enter a number: "))
checknum = number
res = 0
for i in range(1,number):
    if number % i == 0:
        res += i

print("Perfect number." if checknum == res else "Not a perfect number.")

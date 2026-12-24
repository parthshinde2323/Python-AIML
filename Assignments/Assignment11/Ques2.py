num = int(input("Enter a number :"))
counter = 0
while num>0:
    res = num % 10
    counter += 1
    num = int(num / 10)
    
print(counter)

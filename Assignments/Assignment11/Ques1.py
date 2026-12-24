num = int(input("Enter a number :"))
flag = True

if num == 0 or num == 1:
    print("Not a prime number.")

elif num>1:
    for i in range(2,num):
        if num%i==0:
            flag = False
            break

if flag :
    print("Prime number.")
else:
    print("Not a prime number.")
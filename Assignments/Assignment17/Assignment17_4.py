def addition_of_factors(num):
    sum = 0
    for i in range(1,num):
        if num % i == 0:
            sum+=i
    return sum

print("Addition of factors : ",addition_of_factors(int(input("Enter a number :"))))
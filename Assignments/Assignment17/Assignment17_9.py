def ret_num(num):
    counter = 0
    res = 0
    while num > 0:
        res = num % 10
        counter+=1
        num = num // 10
    return counter

print("Total digits : ",ret_num(int(input("Enter a number :"))))
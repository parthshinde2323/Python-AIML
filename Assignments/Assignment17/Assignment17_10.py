def ret_add(num):
    sum = 0
    res = 0
    while num > 0:
        res = num % 10
        sum+=res
        num = num // 10
    return sum

print("Total sum of digits : ",ret_add(int(input("Enter a number :"))))
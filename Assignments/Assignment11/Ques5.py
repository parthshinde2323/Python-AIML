num = int(input("Enter a number :"))
checknum = num
rev_num = 0
while num > 0:
    res = num % 10
    rev_num = (rev_num)*10 + res
    num = int(num/10)
print("Palindrome." if checknum == rev_num else "Not a palindrome")
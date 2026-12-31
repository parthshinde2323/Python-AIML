def chk_prime(num):
    for i in range(2,num):
        if num % i == 0:
            return False
        else :
            return True

print("Prime number." if chk_prime(int(input("Enter a number :"))) else "Not a prime number.")
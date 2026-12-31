from MarvellousNum import ChkPrime
size = int(input("Enter size of list : "))
my_list = []
prime_list = []
for i in range(size):
    my_list.append(int(input("Enter a number : ")))

    if ChkPrime(my_list[i]):
        prime_list.append(my_list[i])

total_sum = sum(prime_list)
print("Prime numbers :", prime_list)
print("Sum of all prime numbers from the list :", total_sum)
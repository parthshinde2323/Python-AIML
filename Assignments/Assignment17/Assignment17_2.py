def print_pattern(num):
    for i in range(num):
        for i in range(num):
            print("*",end=" ")
        print("\n")

num = int(input("Enter a number :"))
print_pattern(num)
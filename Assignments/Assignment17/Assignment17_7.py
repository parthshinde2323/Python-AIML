def print_nums(num):
    for i in range(num):
        for i in range(1,num+1):
            print(i , end=" ")
        print("\n")

print_nums(int(input("Enter a number :")))
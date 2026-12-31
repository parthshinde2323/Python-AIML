def print_pattern(num):
    for i in range(num, 0, -1):
        for j in range(i):
            print("*", end=" ")
        print()

print_pattern(int(input("Enter a number: ")))
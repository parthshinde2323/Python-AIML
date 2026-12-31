def print_num_pattern(num) :
    for i in range(1,num+1):
        for j in range(i):
            print(j+1,end= " ")
        print("\n")

print_num_pattern(int(input("Enter a number : ")))
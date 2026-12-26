check_div = lambda num: (num % 3 == 0 and num % 5 == 0)

my_list = []
print("Enter 5 elements :-")

for i in range(5):
    my_list.append(int(input(f"Enter number {i+1} :")))

print("Numbers divisible by 3 and 5:", list(filter(check_div, my_list)))
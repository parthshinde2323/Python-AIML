check_even = lambda num : num % 2 == 0

my_list = []
print("Enter 5 elements :-")
for i in range(5):
    my_list.append(int(input(f"Enter number {i+1} :")))

print(list(filter(check_even,my_list)))
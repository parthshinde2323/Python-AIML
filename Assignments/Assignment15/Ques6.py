from functools import reduce as r
min_num = lambda a,b : min(a,b)

my_list = []
print("Enter 5 elements :-")
for i in range(5):
    my_list.append(int(input(f"Enter number {i+1} :")))

print("Minimum number from list :",r(min_num,my_list))
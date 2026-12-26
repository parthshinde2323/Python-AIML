from functools import reduce
max_num = lambda a,b:max(a,b)

my_list = []
print("Enter 5 elements :-")
for i in range(5):
    my_list.append(int(input(f"Enter number {i+1} :")))

print("Maximum nmber from list : ",reduce(max_num , my_list))

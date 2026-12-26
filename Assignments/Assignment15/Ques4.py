from functools import reduce

my_list = []
print("Enter 5 elements :-")
for i in range(5):
    my_list.append(int(input(f"Enter number {i+1} :")))
print("Addition of list elements : ",reduce(lambda a,b:a+b,my_list))
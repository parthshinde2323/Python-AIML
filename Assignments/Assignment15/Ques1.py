square = lambda num : num**2

my_list = []
print("Enter 5 elements :-")
for i in range(5):
    my_list.append(int(input(f"Enter number {i+1} :")))

squared_list = list(map(square,my_list))
print(squared_list)
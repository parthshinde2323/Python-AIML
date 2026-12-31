freq = 0
my_list = []
num = int(input("Enter size of list : "))
for i in range(num):
    my_list.append(int(input("Enter a number : ")))
ele = int(input("Enter element to search : "))

for i in my_list:
    if i == ele:
        freq+=1

print(f"{ele} repeated {freq} times in the list.")


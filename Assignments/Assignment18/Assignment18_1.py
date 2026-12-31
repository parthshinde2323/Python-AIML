my_list = []
sum = 0
num = int(input("Enter number of elemenets : "))
for i in range(num):
    my_list.append(int(input("Enter elements :")))
    sum += my_list[i]

print("Sum of all elements : ",sum)
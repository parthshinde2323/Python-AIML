my_list = []

num = int(input("Enter number of elemenets : "))
for i in range(num):
    my_list.append(int(input("Enter elements :")))
    
print("Largest element : ",max(my_list))
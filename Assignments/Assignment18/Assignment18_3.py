my_list = []

num = int(input("Enter number of elemenets : "))
for i in range(num):
    my_list.append(int(input("Enter elements :")))
    
print("Smallest elements : ",min(my_list))
check_list = lambda string : len(string) > 5

my_list = []
print("Enter 5 strings :-")
for i in  range(5):
    my_list.append(input(f"Enter string {i+1} :"))
print("Strings greater than 5 : ",list(filter(check_list,my_list)))
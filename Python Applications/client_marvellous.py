import marvellous_list
def main():
    data = []
    size = int(input("Enter the size of the list: ")) 
    for i in range((size)):
        no = int(input("Enter number:"))
        data.append(no)
    answer = marvellous_list.summation(data)
    print("\nSummation =",answer)
if __name__ == "__main__":
    main()
def main():
    data = []
    size = int(input("Enter the size of the list: ")) 
    for i in range((size)):
        no = int(input("Enter number:"))
        data.append(no)

    sum = 0
    for i in data:
        sum+=i
    print("\nSummation is :",sum)

if __name__ == "__main__":
    main()
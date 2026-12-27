def main():
    data = []
    size = int(input("Enter the size of the list: ")) 
    for i in range((size)):
        no = int(input("Enter number:"))
        data.append(no)

    print("User entered data : ",data)



if __name__ == "__main__":
    main()
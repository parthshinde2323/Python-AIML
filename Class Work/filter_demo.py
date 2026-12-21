def checkEven(num):
    return num % 2 == 0


def main():
    data = [1, 2, 3, 4, 5, 6]
    print("Data : ",data)

    fData = list(filter(checkEven,data))
    print("Filtered Data : ",fData)
    



    
if __name__ == "__main__":
    main()
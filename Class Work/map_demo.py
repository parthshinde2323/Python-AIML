def checkEven(num):
    return num % 2 == 0


def increment(num):
    return num + 1

def main():
    data = [1, 2, 3, 4, 5, 6]
    print("Data : ",data)

    fData = list(filter(checkEven,data))
    print("Filtered Data : ",fData)
    
    mData = list(map(increment,fData))
    print("Mapped Data : ",mData)


    
if __name__ == "__main__":
    main()
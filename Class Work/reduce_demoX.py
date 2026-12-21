from functools import reduce
checkEven = lambda num : (num % 2 == 0)
mappedData = lambda num : (num + 1)
reducedData = lambda no1,no2 : no1+no2
def main():
    data = [1, 2, 3, 4, 5, 6]
    print("Data : ",data)

    fData = list(filter(checkEven,data))
    print("Filtered Data : ",fData)
    mData = list(map(mappedData,fData))
    print("Mapped Data : ",mData)
    rData = reduce(reducedData,mData)
    print("Reduced Data : ",rData)
    
if __name__ == "__main__":
    main()
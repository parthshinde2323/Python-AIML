def checkEven(no):
    return (no % 2 == 0)

def filterX(task , Elements):
    result = []
    for no in Elements :
        ret = task(no)
        if ret:
            result.append(no)
    return result

def main():
    data = [1,2,3,4,5,6]
    print("Input data :",data)

    fData = list(filterX(checkEven,data))
    print("Data after my filter :",fData)

if __name__ == "__main__":
    main()
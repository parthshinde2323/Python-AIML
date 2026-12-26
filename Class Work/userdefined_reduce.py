def checkEven(no):
    return (no % 2 == 0)

def filterX(task , Elements):
    result = []
    for no in Elements :
        ret = task(no)
        if ret:
            result.append(no)
    return result

def increament(no):
    return (no+1)

def mapX(task,Elements):
    result = []
    for no in Elements:
        ret = task(no)
        result.append(ret)
    return result

def addition(a,b):
    return a+b

# [3,5,7,9]
def reduceX(task,elements):
    ret = 0
    for no in elements:
        ret = task(ret,no)
    return ret
    

def main():
    data = [1,2,3,4,5,6,7,8,9]
    print("Input data :",data)

    fData = list(filterX(checkEven,data))
    print("Data after my filter() :",fData)  # 2,4,6,8

    mData = list(mapX(increament,fData))
    print("Data after my map() :",mData) # 3,5,7,9

    rData = reduceX(addition , mData)
    print("Data after my reduce() :",rData) #

if __name__ == "__main__":
    main()
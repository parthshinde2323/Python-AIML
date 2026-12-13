def addition(no1,no2):
    result = 0
    result = no1+no2
    return result

def subtraction(no1,no2):
    result = 0
    result = no1-no2
    return result


def main():
    value1=int(input("Enter no1 : "))
    value2=int(input("Enter no2 : "))
    
    ans = addition(value1,value2)
    print("Addition : ",ans)

    ans = subtraction(value1,value2)
    print("Subtraction : ",ans)

if __name__ == "__main__":
    main()
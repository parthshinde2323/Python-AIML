import arithmatic as ar

def main():
    value1=int(input("Enter no1 : "))
    value2=int(input("Enter no2 : "))
    
    ans = ar.addition(value1,value2)
    print("Addition : ",ans)

    ans = ar.subtraction(value1,value2)
    print("Subtraction :",ans)

if __name__ == "__main__":
    main()
from arithmatic import *
def main():
    value1=int(input("Enter no1 : "))
    value2=int(input("Enter no2 : "))
    
    ans = addition(value1,value2)
    print("Addition : ",ans)

    ans = subtraction(value1,value2)
    print("Subtraction :",ans)

if __name__ == "__main__":
    main()
def main():
    ans = 0
    try :
        no1 = int(input("Enter a number :"))
        no2 = int(input("Enter a number :"))

        ans = no1 / no2 

    except ZeroDivisionError : 
        print("Unable to divide by zero.")

    except ValueError:
        print("Enter a integer.")

    else:
        print("Division is : ",ans)
    finally:
        print("Inside finally block.")


if __name__ == "__main__":
    main()
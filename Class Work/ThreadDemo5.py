
def sum_even(no):
    sum = 0
    for i in range(2,no,2):
        sum+=i
    print("Sum of even elements :",sum)

def sum_odd(no):
    sum = 0
    for i in range(1,no,2):
        sum+=i
    print("Sum of odd elements :",sum)

def main():
    sum_even(250000000)
    sum_odd(250000000)

if __name__ == "__main__":
    main()
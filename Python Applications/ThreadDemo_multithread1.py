import time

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
    start_time = time.perf_counter()

    sum_even(25000000)
    sum_odd(25000000)
    
    end_time = time.perf_counter()

    print(f"Total time taken {end_time-start_time:.4f} seconds.")

if __name__ == "__main__":
    main()
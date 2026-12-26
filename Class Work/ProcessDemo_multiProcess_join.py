import multiprocessing
import time 


def sum_even(no):
    sum = 0
    print("Sum_Even Thread started. ")
    for i in range(2,no,2):
        sum+=i
    print("Sum of even elements :",sum)

def sum_odd(no):
    sum = 0
    print("Sum_Odd Thread started. ")

    for i in range(1,no,2):
        sum+=i
    print("Sum of odd elements :",sum)

def main():
    print("Main thread started.")
    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target= sum_even,args = (90000000,))
    t2 = multiprocessing.Process(target= sum_odd,args = (90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    end_time = time.perf_counter()

    print(f"Total time taken {end_time-start_time:.4f} seconds.")
    print("Main thread terminated...")

if __name__ == "__main__":
    main()
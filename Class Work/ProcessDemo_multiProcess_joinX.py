import multiprocessing
import os

def sum_even():
    print("Sum_Even process started with PID :",os.getpid())
    print("PID of Parent of Sum_Even is :",os.getppid())

def sum_odd():
    print("Sum_Odd process started with PID :",os.getpid())
    print("PID of Parent of Sum_Odd is :",os.getppid())



def main():
    print("Main process started with PID :",os.getpid())
    print("Parent Process ID (CMD) of Main Process :", os.getppid())

    t1 = multiprocessing.Process(target= sum_even)
    t2 = multiprocessing.Process(target= sum_odd)

    t1.start()
    t2.start()

    t1.join()

    print("Main process terminated...")

if __name__ == "__main__":
    main()
import threading
import time

def add(a,b):
    ans = a+b
    print("Addition is :",ans)

def sub(a,b):                                         
    ans = a-b
    print("Subtraction is :",ans)

def main():
    start_time = time.perf_counter()
    print("Main thread started.")

    t1 = threading.Thread(target=add,args=(11,10,))
    t2 = threading.Thread(target=sub,args =(11,10,))

    t1.start()
    t2.start()

    print("Main thread terminated.")
    end_time = time.perf_counter()
    print(f"Total time :{end_time-start_time}")  #run MultiThread1.py to see the time difference bet serial
                                                 # parallel tasking
    

if __name__ == "__main__":
    main()
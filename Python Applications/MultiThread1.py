import time
def add(a,b):
    ans = a+b
    print("Addition is :",ans)

def sub(a,b):                                          #Serial processing 
    ans = a-b
    print("Subtraction is :",ans)

def main():
    start_time = time.perf_counter()
    print("Main thread started.")

    add(11,10)
    sub(11,10)

    print("Main thread terminated.")
    end_time = time.perf_counter()
    print(f"Total time :{end_time-start_time}")

if __name__ == "__main__":
    main()
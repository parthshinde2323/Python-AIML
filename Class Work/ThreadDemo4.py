import threading

def demo():
    print("Inside demo : ",threading.get_ident())

def Hello():
    print("Inside Hello : ",threading.get_ident())

def main():
    print("Inside main : ",threading.get_ident())

    t1 = threading.Thread(target = demo)
    t2 = threading.Thread(target = Hello)
    t1.start()
    t2.start()

if __name__ == "__main__":
    main()
#python demo.py
#python demo.py --h
#python demo.py --u
#python demo.py 21 7

import sys
def main():
    if (len(sys.argv)==1):
        print("Unable to proceed.")
        print("Use --h for getting help.")
        print("Use --u for getting usage of automation script.")
        return

    if (len(sys.argv) == 2):
        if sys.argv[1] == "--h" or sys.argv[1] == "--H":
            print("For division enter two numbers seprated by space.")
            print(f"Example : python {sys.argv[0]} 21 7")
            return
        
        elif sys.argv[1] == "--u" or sys.argv[1] == "--U":
            print(f"Usage : python {sys.argv[0]} 21 7")
            print("First arguement : any number")
            print("Second arguement : any number")

            return
        else :
            print("Invalid Flag : Use either --h or --u .")
            return

    if len(sys.argv) != 3:
        print("Invalid number of arguements.")
        return 


    print("-"*40)
    print("----- Marvellous Automation System -----")
    print("-"*40)

    no1 = int(sys.argv[1])
    no2 = int(sys.argv[2])

    ans = no1 / no2 
    print("Division is : ",ans)

    print("-"*40)
    print("-------------- Thank You ---------------")
    print("-"*40)


if __name__ == "__main__":
    main()
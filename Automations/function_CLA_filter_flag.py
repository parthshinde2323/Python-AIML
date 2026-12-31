#python demo.py
#python demo.py --h
#python demo.py --u
#python demo.py 21 7


import sys
def main():
    if (len(sys.argv)==1):
        print("Unable to proceed.")
        print("Use --h for getting help.")
        print("Use --u for getting usage of automation script..")
        return

    if len(sys.argv) != 3:
        print("Invalid number of arguements.")
        return 
    
    no1 = int(sys.argv[1])
    no2 = int(sys.argv[2])

    ans = no1 / no2 
    print("Division is : ",ans)



if __name__ == "__main__":
    main()
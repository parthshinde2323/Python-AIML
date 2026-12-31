import schedule
import datetime

def display():
    print("Jay Ganesh....")

def main():
    print("Inside task schedular.",datetime.datetime.now())
    schedule.every(5).seconds.do(display)

    #wait

if __name__ == "__main__":
    main()


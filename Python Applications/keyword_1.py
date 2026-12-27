def display(name,marks,age):      #keyword args
    print("Student's name : ",name)
    print("Student's marks : ",marks)
    print("Student's age : ",age)

def main():
    display(age=34,name = "Rahul",marks = 78.90)
    #display(Age=34,name = "Rahul",78.90) -> Not allowed to nont give one of the keyword

    display(name = "Pooja" ,marks = 76.48, age = 36)

    





if __name__ == "__main__":
    main()
marks = float(input("Enter marks : "))

if marks >= 75 :
    print("Distinction.")
elif marks >= 60 and marks <75:
    print("First class.")
elif marks >= 50 and marks < 60:
    print("Second class.")
else :
    print("Fail.")
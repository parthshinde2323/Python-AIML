def summation(values):
    sum = 0
    for i in values:
        sum+=i
    return sum

def main():
    data = []
    size = int(input("Enter the size of the list: ")) 
    for i in range((size)):
        no = int(input("Enter number:"))
        data.append(no)
    answer = summation(data)
    print("\nSummation =",answer)
if __name__ == "__main__":
    main()
def area(PI = 3.14,radius ):  #Error = always keep deafult args at the end 
    result = None
    result = radius*radius*PI
    return result

def main():
    ans = area(10.5)
    print(ans)
    ans = area(10.5,7.5)
    print(ans)
    ans = area(PI = 7.5 , radius=10.5)
    print(ans)

if __name__ == "__main__":
    main()
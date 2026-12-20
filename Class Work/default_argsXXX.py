def area(radius = 10.5, PI = 3.14):
    result = None
    result = radius*radius*PI
    return result

def main():
    ans = area()
    print(ans)
    ans = area(20.5)
    print(ans)
    ans = area(20.5,7.5)
    print(ans)

if __name__ == "__main__":
    main()
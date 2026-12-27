def area(radius, PI):
    result = None
    result = radius*radius*PI
    return result

def main():
    ans = area(10.5,3.14)
    print(ans)

    ans = area(PI = 3.14,radius = 10.5)
    print(ans)

if __name__ == "__main__":
    main()
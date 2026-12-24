# Write a Lambda function which accepts one number and returns cube of that number 

def main():
    Cube = lambda No : No * No * No

    Ans = Cube(3)

    print("Cube is :",Ans)

if __name__ == "__main__":
    main()

# Write a program which accepts one number and prints factorial of that the number 


def Factorial():
    num = int(input("Enter number: "))
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print(fact)


def main():
    Factorial()


if __name__ == "__main__":
    main()

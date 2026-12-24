# Write a program which accepts one number and prints binary equivalent 

def Binary():

    num = int(input("Enter a Number :"))
    Ans = 0

    while num > 0:
        digit = num % 2
        Ans = Ans * 10 + digit
        num = num // 2

    print("Binary Number :", Ans)


def main():
    Binary()


if __name__ == "__main__":
    main()
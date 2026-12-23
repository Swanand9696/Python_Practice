# Write a program which accepts one number and prints sum of first N natural numbers :


def SumNatural():
    num = int(input("Enter number: "))
    sum = 0

    for i in range(1, num + 1):
        sum = sum + i

    print(sum)


def main():
    SumNatural()


if __name__ == "__main__":
    main()

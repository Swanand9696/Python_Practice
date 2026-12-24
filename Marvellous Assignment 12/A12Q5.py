# Write a  program which accepts one number and prints that manay numbers in reverse order 


def DisplayNumbers():

    num = int(input("Enter a Number : "))

    for i in range(num, 0, -1):
        print(i)


def main():
    DisplayNumbers()


if __name__ == "__main__":
    main()
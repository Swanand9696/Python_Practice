# Write a program which accepts one number and prints that many numbers starting from 1 

def DisplayNumbers():

    num = int(input("Enter a Number : "))

    for i in range(1, num + 1):
        print(i)


def main():
    DisplayNumbers()


if __name__ == "__main__":
    main()
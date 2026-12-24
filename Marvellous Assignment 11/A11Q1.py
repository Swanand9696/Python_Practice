# write a program which accepts one number and checks wheather it is prime or not 

def CheckPrime():
    num = int(input("Enter number: "))
    Result = 0

    for i in range(2, num):
        if num % i == 0:
            Result = Result + 1

    if Result == 0 and num > 1:
        print("it is Prime Number")
    else:
        print("it is Not Prime Number")


def main():
    CheckPrime()


if __name__ == "__main__":
    main()
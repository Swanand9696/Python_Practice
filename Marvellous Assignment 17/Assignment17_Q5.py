"""
Q5.Write a program which accepts one number from user and check wheather number is prime or not 
Input: 5        Output : it is prime number 
"""

def ChkPrime():

    No = int(input("Enter a Number : "))

    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:
        return True
    else:
        return False

def main():

    Ans = ChkPrime()

    if Ans == True:
        print("It is Prime Number")
    else:
        print("It is Not Prime Number")


if __name__ == "__main__":
    main()

"""
Q5.Q5. Write a program which accepts N numbers from user and store it into List.
Return addition of all prime numbers from that List. Main python file should 
accept N numbers from user and pass each number to ChkPrime() function which 
is part of our user defined module named as MarvellousNum. Name of the function 
from main python file should be ListPrime().
"""
import MarvellousClient

def ListPrime(Values):

    Sum = 0

    for X in Values:
        if MarvellousClient.ChkPrime(X):
            Sum = Sum + X

    return Sum


def main():

    Data = []

    Size = int(input("Enter Number Of Elements :"))

    print("Please Enter The Elements")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = ListPrime(Data)

    print("Addition of Prime Numbers :", Ans)


if __name__ == "__main__":
    main()
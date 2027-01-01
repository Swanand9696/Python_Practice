"""
Write a program which contains filter(), map() and reduce() in it.
Python application which contains one list of numbers. List 
contains the numbers which are accepted from user. Filter should
filter out all prime numbers. Map function will multiply each number by 2.
Reduce will return Maximum number from that numbers. (You can also use normal 
functions instead of lambda functions).
"""

from functools import reduce

def CheckPrime(No):

    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    return Count == 2

def Double(No):
    return No * 2


def Maximum(No1, No2):

    if No1 > No2:
        return No1
    else:
        return No2

def main():

    Data = [2, 70, 11, 10, 17, 23, 31, 77]

    print("Input Data :", Data)

    FData = list(filter(CheckPrime, Data))
    print("Data After Filter :", FData)

    MData = list(map(Double, FData))
    print("Data After Map :", MData)

    RData = reduce(Maximum, MData)
    print("Output of Reduce :", RData)

if __name__ == "__main__":
    main()
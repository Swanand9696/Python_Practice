"""
Write a program which contains filter(), map() and reduce() in it.
Python application contains one list of numbers. Filter out all 
numbers which are greater than or equal to 70 and less than or equal
to 90. Map function will increase each number by 10. Reduce will 
return product of all numbers.
"""

from functools import reduce

Check = lambda No : (No >= 70 and No <= 90)

Increment = lambda No : No + 10

Mult = lambda No1, No2 : No1 * No2

def main():

    Data = [4, 34, 36, 76, 68, 24, 89, 23, 86, 90, 45, 70]

    print("Input Data :", Data)

    FData = list(filter(Check, Data))
    print("Data After Filter :", FData)

    MData = list(map(Increment, FData))
    print("Data After Map :", MData)

    RData = reduce(Mult, MData)
    print("Output of Reduce :", RData)


if __name__ == "__main__":
    main()
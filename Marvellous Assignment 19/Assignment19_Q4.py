"""
Q4. Write a program which contains filter(), map() and reduce() in it. Python application 
contains one list of numbers. Filter should filter out all even numbers. Map function will
calculate the square of each number. Reduce will return addition of all numbers from the list.
"""

from functools import reduce

CheckEven = lambda No : (No % 2 == 0)

Square = lambda No : No * No

Addition = lambda No1, No2 : No1 + No2


def main():

    Data = [5, 2, 3, 4, 1, 6, 7, 8, 9, 10]

    print("Input Data :", Data)

    FData = list(filter(CheckEven, Data))
    print("Data After Filter :", FData)

    MData = list(map(Square, FData))
    print("Data After Map :", MData)

    RData = reduce(Addition, MData)
    print("Output of Reduce :", RData)


if __name__ == "__main__":
    main()
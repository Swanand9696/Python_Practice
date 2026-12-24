# Write a lambda function using reduce() which accepts a list of numbers and returns maximum number.

from functools import reduce

Maximum = lambda No1, No2 : No1 if No1 > No2 else No2


def main():

    Data = [10, 25, 5, 40, 15]

    print("Input Data :", Data)

    Ans = reduce(Maximum, Data)

    print("Maximum Number is :", Ans)


if __name__ == "__main__":
    main()
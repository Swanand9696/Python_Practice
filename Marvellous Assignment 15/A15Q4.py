# Write a lambda function using reduce() which accepts a list of number and returns the addition of all elements 

from functools import reduce

Addition = lambda No1, No2 : No1 + No2


def main():

    Data = [1, 2, 3, 4, 5]

    print("Input Data :", Data)

    Ans = reduce(Addition, Data)

    print("Addition is :", Ans)


if __name__ == "__main__":
    main()
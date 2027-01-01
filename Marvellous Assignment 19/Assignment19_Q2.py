"""
Write a program which contains one lambda function which 
accepts two parameters and return its multiplication.
"""

Mult = lambda No1, No2 : No1 * No2


def main():

    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Mult(Value1, Value2)

    print("Multiplication is :", Ans)


if __name__ == "__main__":
    main()
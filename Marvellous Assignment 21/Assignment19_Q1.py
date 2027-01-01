"""
Q1. Write a Program which contains one lambda function which accepts one 
parameter and returns power of two 
"""

Power = lambda No : No ** 2


def main():

    No = int(input("Enter a Number : "))

    Ans = Power(No)

    print("Power of Two is :", Ans)


if __name__ == "__main__":
    main()
"""
Write a program which accept one number from user and return addition of its factors.
"""

def SumFactors():

    No = int(input("Enter a Number : "))

    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    return Sum

def main():

    Ans = SumFactors()
    print("Addition of Factors :", Ans)

if __name__ == "__main__":
    main()
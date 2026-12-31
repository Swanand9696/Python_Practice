"""
Q10. Write a program which accept number from user and eturn addition of digits in that number 

Input : 5187934     Output: 37
"""

def SumDigit():

    No = int(input("Enter a Number : "))

    Sum = 0

    while No > 0:

        Digit = No % 10

        Sum = Sum + Digit

        No = No // 10

    return Sum

def main():

    Ans = SumDigit()
    print("Addition of Digits :", Ans)

if __name__ == "__main__":
    main()
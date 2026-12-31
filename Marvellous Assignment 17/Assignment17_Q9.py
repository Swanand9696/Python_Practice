"""
Q9. Write a program which accepts number from user and return number of digit in that number 

Input: 1234567    Output : 7
"""

def CountDigit():

    No = int(input("Enter a Number : "))

    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1

    return Count

def main():

    Ans = CountDigit()
    print("Number of Digits :", Ans)

if __name__ == "__main__":
    main()
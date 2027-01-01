"""
Q1. Write a program which accepts n numbers from users and store into List > Return
Addition of all elements from that list.
"""

def Summation(Values):

    Sum = 0

    for X in Values:
        Sum = Sum + X

    return Sum

def main():

    Data = []

    Size = int(input("Enter Number Of Elements :"))

    print("Please Enter The Elements")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = Summation(Data)

    print("Summation is :", Ans)

if __name__ == "__main__":
    main()
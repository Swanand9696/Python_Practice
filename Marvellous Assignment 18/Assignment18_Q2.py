"""
Q2. Write a program which accepts N Numbers from user  and store it into List.Return Maximum
number from that List

Input: Number of elements :7
Output Elements : 13  5  45  7  56  34
Output : 56
"""

def Maximum(Values):

    Max = Values[0]

    for X in Values:
        if X > Max:
            Max = X
    return Max

def main():
    
    Data = []

    Size = int(input("Enter Number of elements :"))

    print("Please Enter the elements ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = Maximum(Data)

    print("Maximum Number is :",Ans)    

if __name__ == "__main__":
    main()
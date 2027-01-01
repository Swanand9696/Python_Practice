"""
Write a program which acceptN numbers from user and store it into list Return Minimum Number from that list 

"""

def Minimum(Values):

    Min = Values[0]

    for X in Values:
        if X < Min:
            Min = X
    return Min

def main():

    Data = []

    Size  = int(input("Enter Number of Elements :")) 

    print("Please Enter The Elements ")

    for i in range (Size):
        no = int(input())
        Data.append(no)

    Ans = Minimum(Data)

    print("Minimum Number is :",Ans) 

if __name__ == "__main__":
    main()             
"""
Q4. Write a program which accepts N numbers from user and store it into list Accepts one another number from user and return frequency of that number from list 

Input: Numbers of elements :11
Input Elements: 13  5  45  7  4  56  5  34  2  5  65 
Element to Search : 5
Output : 3
"""

def Frequency(Values,No):

    Count = 0 

    for X in Values :
        if X == No :
            Count = Count + 1
    return Count        

def main():
    Data = []

    Size = int(input("Enter Number of Elements :"))

    print("Please Enter The Elements ")

    for i in range (Size):
        no = int(input())
        Data.append(no)

    Numbers = int(input("Element to search :"))

    Ans = Frequency(Data,Numbers)

    print("Frequency is :",Ans)     

if __name__ == "__main__":
    main()
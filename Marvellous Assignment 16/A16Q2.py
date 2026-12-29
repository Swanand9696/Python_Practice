
'''
Q2 Write a program which contains one function named as ChkNum() which accept one paramater as number if number is even then it should
display "Even number" otherwise display "Odd number" on console 
Input : 11             Output : Odd Number
Input : 8              Output : Even Number

'''
def ChkNum(No):
   
    if No % 2 == 0:
        print("Number is Even")
    else:
        print("Number is Odd")    

def main():

    No = int(input("Enter a Number :"))

    ChkNum(No)

if __name__ == "__main__":
    main()
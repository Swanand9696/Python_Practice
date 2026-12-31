"""
Q7. Write a program which accepts one number and display below patterns.

Input: 5

Output:    1    2    3    4   5 
           1    2    3    4   5  
           1    2    3    4   5 
           1    2    3    4   5 
           1    2    3    4   5 
"""

def Pattern():

    No = int(input("Enter a Number : "))

    for i in range(No):

        for j in range(1, No + 1):
            print(j, end="   ")

        print()

def main():

    Pattern()

if __name__ == "__main__":
    main()
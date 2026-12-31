"""
Q3.Write a Program  Which Accept one number from User and returns its factorial 
Input : 5          Output: 120
"""

def Factorial():

    No = int(input("Enter a Number : "))

    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact


def main():

    Ans = Factorial()
    print("Factorial is :", Ans)


if __name__ == "__main__":
    main()
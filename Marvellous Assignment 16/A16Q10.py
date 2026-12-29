"""
Q10.Write a program which accept name from user and display length of its name

Input : Marvallous          Output : 10 
"""

def Display(Name):

    Ans = len(Name)

    print("Length of name is :", Ans)


def main():

    Name = input("Enter your name : ")

    Display(Name)


if __name__ == "__main__":
    main()


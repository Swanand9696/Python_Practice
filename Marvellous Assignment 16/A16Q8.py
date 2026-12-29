"""
Q8.Write a program which accept number from user and print that number of "*" on
Screen.
Input : 5    Output : * * * * * 

"""

def Display(No):

    for i in range(No):
        print("*",end =" ")


def main():
    No = int(input("Enter a Number :"))

    Ans = Display(No)
    return Ans

if __name__ == "__main__":
    main() 

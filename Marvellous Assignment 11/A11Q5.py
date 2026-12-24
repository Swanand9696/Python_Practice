# Write A program which accepts one number and checks wheather is is palandrome or not 

def CheckPalindrome():

    num = int(input("Enter a number :"))
    Result = num
    Ans = 0


    while num > 0:
        digit = num % 10 
        Ans = Ans * 10 + digit
        num = num // 10

    if Result == Ans :
        print("Palindrome Number " )
    else:
        print("Not Palindrome Number ")
            


def main():
    CheckPalindrome()

if __name__ == "__main__":
    main()
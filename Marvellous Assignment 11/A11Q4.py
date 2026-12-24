# Write a program Which accepts one number and prints reverse of that number 

def ReverseNumber():

    num = int(input("Enter a Number :"))
    Ans = 0 

    while num > 0:
        digit = num % 10 
        Ans = Ans * 10 + digit
        num = num // 10
    print("Reverse Number :",Ans)     


def main():
    ReverseNumber()

if __name__ == "__main__":
    main()
# Write a program Which Contains one function ChkGreater() that accepts two numbers and prints the greater number :

def ChkGreater():
    num1 = int(input("Enter First Number : "))
    num2 = int(input("Enter Second Number : "))

    if num1 > num2:
        print("Greater number is:", num1)

    elif num2 > num1:
        print("Greater number is:", num2)
    else:
        print("Both Numbers Are Equal ")     

def main():
    ChkGreater()

if __name__ == "__main__":
    main()
# Write a program which accepts one number and prints count of digit in that number 

def countDigits():

    num = int(input("Enter a Number :"))

    Result = 0 

    while num > 0:
        num = num // 10
        Result = Result + 1

    print("Count of Digits :",Result)    


def main():
    countDigits()

if __name__ == "__main__":
    main()
# Write a Program Which Accepts oe number and prints sum of digits 

def SumDigits():

    num = int(input("Enter a Digit :"))
    Sum  = 0 

    while num > 0:
        digit = num % 10 
        Sum = Sum + digit 
        num = num // 10
    print("Sum of digits",Sum)    


def main():
    SumDigits()

if __name__ == "__main__":
    main()
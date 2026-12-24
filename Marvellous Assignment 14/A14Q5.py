# Write a lambda function which accepts one number and returns True if number is even otherwise False

def main():
    
    Even = lambda No : No % 2 == 0

    Ans = Even(10)

    print("Number is Even :",Ans)

if __name__ == "__main__":
    main()
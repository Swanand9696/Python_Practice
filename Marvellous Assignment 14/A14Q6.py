# Write a lambda function which accepts one number and returns True if number is odd otherwise false

def main():
    Odd = lambda No : No % 2 != 0

    Ans = Odd(5)

    print("Number is Odd :",Ans)

if __name__ == "__main__":
    main()
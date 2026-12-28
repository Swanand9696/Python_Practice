# This program performs division and handles ZeroDivisionError and ValueError
def main():

    # Initialize answer with zero
    Ans = 0 

    # Write code that may generate an exception
    try:

        # Accept first number from user
        print("Enter First Number :")
        No1 = int(input())

        # Accept second number from user
        print("Enter Second Number :")
        No2 = int(input())

        # Divide first number by second number
        Ans = No1 / No2

    # Handle division by zero exception
    except ZeroDivisionError:
        print("Unable to devide by Zero")

    # Handle invalid integer input exception
    except ValueError:
        print("Unable to divide with non integr value")

    # Display division result
    print("Division is :",Ans)

# Starter Function
if __name__ == "__main__":
    main()


# Serial Processing


# Function to perform addition
def Add(A, B):

    Ans = A + B

    # Display addition result
    print("Addition is :", Ans)


# Function to perform subtraction
def Sub(A, B):

    Ans = A - B

    # Display subtraction result
    print("Substraction is :", Ans)


# Main Function
def main():

    print("main thread started")

    # Call Addition Function
    Add(11, 10)

    # Call Subtraction Function
    Sub(11, 10)

    print("main thread terminated")


# Application Starter
if __name__ == "__main__":
    main()

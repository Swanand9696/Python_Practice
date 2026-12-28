
# Parallel Processing

# Import threading module
import threading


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

    # Create first thread for addition
    t1 = threading.Thread(target=Add, args=(11, 10,))

    # Create second thread for subtraction
    t2 = threading.Thread(target=Sub, args=(11, 10,))

    print("main thread terminated")


# Application Starter
if __name__ == "__main__":
    main()

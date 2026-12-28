
# Import time module
import time

# Import threading module
import threading


# Function to calculate sum of even numbers
def SumEven(No):

    Sum = 0

    print("SumEven thread started...")

    # Calculate sum of even numbers
    for i in range(2, No, 2):
        Sum = Sum + i

    # Display sum of even numbers
    print("Sum of even elements:", Sum)


# Function to calculate sum of odd numbers
def SumOdd(No):

    Sum = 0

    print("SumOdd thread started...")

    # Calculate sum of odd numbers
    for i in range(1, No, 2):
        Sum = Sum + i

    # Display sum of odd numbers
    print("Sum of odd elements:", Sum)


# Main Function
def main():

    print("main thrade started...")

    # Start execution time
    start_time = time.perf_counter()

    # Create first thread for even numbers
    t1 = threading.Thread(target=SumEven, args=(90000000,))

    # Create second thread for odd numbers
    t2 = threading.Thread(target=SumOdd, args=(90000000,))

    # Start first thread
    t1.start()

    # Start second thread
    t2.start()

    # Wait until first thread completes
    t1.join()

    # Wait until second thread completes
    t2.join()

    # End execution time
    end_time = time.perf_counter()

    # Display total execution time
    print(f"Time Required :{end_time - start_time:.4f}")

    print("main thrade terminated...")


# Application Starter
if __name__ == "__main__":
    main()

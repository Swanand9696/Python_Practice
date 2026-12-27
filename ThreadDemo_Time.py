# Import time module to calculate execution time
import time

# Function to calculate sum of even numbers
def SumEven(No):

    Sum = 0

    # Traverse even numbers
    for i in range(2, No, 2):
        Sum = Sum + i

    # Display sum of even numbers
    print("Sum of even elements:", Sum)

# Function to calculate sum of odd numbers
def SumOdd(No):
    Sum = 0
    # Traverse odd numbers

    for i in range(1, No, 2):
        Sum = Sum + i

    # Display sum of odd numbers
    print("Sum of odd elements:", Sum)

# Main Function
def main():

    # Start execution time
    start_time = time.perf_counter()

    # Calculate sum of even numbers
    SumEven(9900000000)

    # Calculate sum of odd numbers
    SumOdd(9900000000)

    # End execution time
    end_time = time.perf_counter()

    # Display total execution time
    print(f"Time Required : {end_time - start_time:.4f}")

# Application Starter
if __name__ == "__main__":
    main()

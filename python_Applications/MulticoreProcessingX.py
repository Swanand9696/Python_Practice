# Import multiprocessing module
import multiprocessing

# Import time module
import time

# Import os module
import os

# Function to calculate sum of cubes
def SumCube(No):

    Sum = 0

    # Display current worker process ID
    print("PID is :", os.getpid())

    # Calculate sum of cubes from 1 to No
    for i in range(1, No + 1):
        Sum = Sum + (i ** 3)

    # Return final sum
    return Sum


# Main Function
def main():

    # Display main process ID
    print("PID of main process is :", os.getpid())

    # Start execution time
    start_time = time.perf_counter()

    # Store multiple numbers in a list
    Data = [10000000, 20000000, 30000000, 40000000]

    # Create empty list to store results
    Result = []

    # Create multiprocessing Pool
    pobj = multiprocessing.Pool()

    # Distribute Data among worker processes
    Result = pobj.map(SumCube, Data)

    # Close the Pool
    pobj.close()

    # Wait until all processes complete
    pobj.join()

    # End execution time
    end_time = time.perf_counter()

    # Display final results
    print(Result)

    # Display total execution time
    print(f"time required {end_time - start_time:.4f}")

# Application Starter
if __name__ == "__main__":
    main()

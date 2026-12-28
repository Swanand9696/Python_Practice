# Import User Defined Module
from MarvellousTools import *

# Lambda Functions
CheckEven = lambda No: (No % 2 == 0)

Increment = lambda No: No + 1

Addition = lambda A, B: A + B

# Main Function
def main():

    # Original Data
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("Input Data :", Data)

    # Apply User Defined Filter
    FData = list(filterX(CheckEven, Data))
    print("Data After Filter :", FData)

    # Apply User Defined Map
    MData = list(mapX(Increment, FData))
    print("Data After Map :", MData)

    # Apply User Defined Reduce
    RData = reduceX(Addition, MData)
    print("Data After Reduce :", RData)

# Application Starter
if __name__ == "__main__":
    main()    # 6



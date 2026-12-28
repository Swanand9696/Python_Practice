# User Defined Filter, Map and Reduce using Lambda

# Lambda Functions
CheckEven = lambda No: (No % 2 == 0)

Increment = lambda No: No + 1

Addition = lambda A, B: A + B

# User Defined Filter
def filterX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)

        if (Ret == True):
            Result.append(no)

    return Result

# User Defined Map
def mapX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result

# User Defined Reduce
def reduceX(Task, Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret, no)

    return Ret

# Main Function
def main():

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
    main()    # 4

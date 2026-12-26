
# User Defined Filter and Map Function

# Check whether number is even or not
def CheckEven(No):
    return (No % 2 == 0)


# Increment the number by 1
def Increment(No):
    return No + 1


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


# Main Function
def main():

    Data = [1, 2, 3, 4, 5, 6]
    print("Input Data :", Data)

    # Apply User Defined Filter
    FData = list(filterX(CheckEven, Data))
    print("Data After Filter :", FData)

    # Apply User Defined Map
    MData = list(mapX(Increment, FData))
    print("Data After Map :", MData)


# Application Starter
if __name__ == "__main__":
    main()    # 2

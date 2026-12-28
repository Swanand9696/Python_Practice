# MarvellousTools.py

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

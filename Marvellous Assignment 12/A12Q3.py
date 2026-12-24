#Write a program which accepts two numbers and print addition subtraction multiplication and division

def Addition(No1, No2):
    Result = No1 + No2
    return Result


def Substraction(No1, No2):
    Result = No1 - No2
    return Result


def Multiplication(No1, No2):
    Result = No1 * No2
    return Result


def Division(No1, No2):
    Result = No1 / No2
    return Result


def main():

    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Addition(Value1, Value2)
    print("Addition is : ", Ans)

    Ans = Substraction(Value1, Value2)
    print("Substraction is : ", Ans)

    Ans = Multiplication(Value1, Value2)
    print("Multiplication is : ", Ans)

    Ans = Division(Value1, Value2)
    print("Division is : ", Ans)


if __name__ == "__main__":
    main()
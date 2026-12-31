"""
Q1. Create on module named as as Arithmatic which contains 4 functions as Add() for addition, Sub()
for substraction mult() for multiplication and Div() for division All functions acctions two parameters 
as number and perform the operation write on python program which call all the functions from Arithmatic 
module by accepting the parameters from user 

"""


import Arithmatic


def main():

    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Arithmatic.Addition(Value1, Value2)
    print("Addition is :", Ans)

    Ans = Arithmatic.Sub(Value1, Value2)
    print("Subtraction is :", Ans)

    Ans = Arithmatic.Mult(Value1, Value2)
    print("Multiplication is :", Ans)

    Ans = Arithmatic.Div(Value1, Value2)
    print("Division is :", Ans)


if __name__ == "__main__":
    main()
# Write a lambda function using reduce () which accepts a list of numbers and returns the product of all elements 

from functools import reduce

Multiplication = lambda No1,No2 : No1 * No2

def main():

    Data = [1,2,3,4,5,6,7]

    print("Input Dta ",Data)

    Ans = reduce(Multiplication,Data)

    print("Multiplication is :",Ans)

if __name__ == "__main__":
    main()    
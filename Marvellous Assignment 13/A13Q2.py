# Write a program which accept radious of circle and prints area of circle 

def AreaOfCircle(PI = 3.14):

    Radious = int(input("Enter the Radious :"))

    Ans = PI * Radious * Radious 

    print("Area of Circle :",Ans)



def main():
    AreaOfCircle()

if __name__ == "__main__":
    main()
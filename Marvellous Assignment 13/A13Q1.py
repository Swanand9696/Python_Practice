# Write a program which accepts length and width of rectangle and prints area 

def Area():

    length = int(input("Enter Length :"))
    width = int(input("Enter Width : "))

    Ans = length * width 
    print("Area of Rectangle :",Ans)


def main():
    Area()

if __name__ == "__main__":
    main()
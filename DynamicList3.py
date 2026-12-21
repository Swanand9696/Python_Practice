def main():
    Data = []
    Size = int(input("Enter Number Of Elements :"))

    print("Please Enter A elemnets ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Sum = 0

    for X in Data:
        Sum = Sum +X

    print("Summation is :",Sum)    


if __name__ == "__main__":
    main()
def Summation(Values):
    Sum = 0 

    for X in Values:
        Sum = Sum + X

    print("Summation is :",Sum)



def main():
    Data = []
    Size = int(input("Enter The Number Of Elements :"))

    print("Please Enter A Elements")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Summation(Data)    

if __name__ == "__main__":
    main()
def Summation(Values):

    Sum = 0
    for X in Values:
        Sum = Sum + X
    return Sum    


def main():
    Data = []
    Size = int(input("Enter The Number Of Elements :"))

    print("Please Enter The  Elements ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Answer = Summation(Data)
    print("Summation Is :",Answer)    



if __name__ == "__main__":
    main()
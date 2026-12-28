CheckEven = lambda No : (No % 2 == 0)

def main():
    Data = [1,2,3,4,5,6,7]
    print("Input Data :",Data)

    FData = list(filter(CheckEven,Data))    #17
    print("Data After Filter :",FData)


if __name__ == "__main__":
    main()
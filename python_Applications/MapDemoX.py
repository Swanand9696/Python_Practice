CheckEven = lambda No :(No % 2 ==0)

Increment = lambda No : No+1

def main():
    Data = [1,2,3,4,5,6,7]
    print("Input Data :",Data)

    FData = list(filter(CheckEven,Data))
    print("Data After Filter :",FData)

    MData = list(map(Increment,MData))
    print("Data After Map :",MData)

if __name__ == "__main__":
    main()    
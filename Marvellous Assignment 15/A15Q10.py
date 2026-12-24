#Write a lambda function using filter() which accepts a list of numbers and returns count of even numbers.

CheckEven = lambda No : (No % 2 == 0)


def main():
    Data = [1,2,3,4,5,6,7,8]

    print("Input Data ",Data)

    FData = list(filter(CheckEven,Data))

    print("Data After Filter :",FData)

    print("Count of Even Numbers ",len(FData))


if __name__ == "__main__":
    main()
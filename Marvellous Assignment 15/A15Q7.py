# Write a lambda function using filter() which accepts a list of string and returns a list of string having length greater than 5 

CheckLength = lambda Name : (len(Name) > 5)


def main():

    Data = ["Apple", "Banana", "Mango", "Orange", "Pineapple"]

    print("Input Data :", Data)

    FData = list(filter(CheckLength, Data))

    print("Data After Filter :", FData)


if __name__ == "__main__":
    main()
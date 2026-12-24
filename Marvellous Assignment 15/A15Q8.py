# Write a lambda function using filter () which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5 

CheckNumber = lambda No : (No % 3 == 0 and No % 5 == 0)

def main():
    
    Data = [10,20,30,40,50,60,70]

    print("Input Data :",Data)

    Fdata = list(filter(CheckNumber,Data))

    print("Data After Filter :",Fdata)

if __name__ == "__main__":
    main()    
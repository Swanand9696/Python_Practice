import sys

def main():
    Value = int(input("Enter a Number : "))

    print("Data Type ",type(Value))
    print("Memory Address",id(Value))
    print("Size in Bytes :", sys.getsizeof(Value))

main()
print("End Application ")

if __name__ == "__main__":        # Strater
    main()




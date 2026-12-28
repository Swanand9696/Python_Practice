def main():
    Data = []
    Size = int(input("Enter Number Of Elements :"))

    print("Please Enter The Element ")

    for i in range(Size):
        no = int(input())
        Data.append(no)  

    print("User Entered Data :",Data)    

if __name__ == "__main__":
    main()
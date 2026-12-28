def Summation(Values):
    print("VALUES FROM SUMMATION FUNCTION",Values)



def main():        
    Data = []

    Size = int(input("Enter Number Of Elements :"))
    
    
    print("Please Enter The Elements")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Summation(Data)    

if __name__ == "__main__":
    main()

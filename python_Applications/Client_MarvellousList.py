import MarvellousList

def main():                            #7
    Data = []

    Size = int(input("Enter Number Of Elements :"))
    
    
    print("Please Enter The Elements")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Answer = MarvellousList.Summation(Data)    
    print("Summation is :",Answer)
    
    
if __name__ == "__main__":
    main()

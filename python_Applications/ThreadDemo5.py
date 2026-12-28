
def SumEven(No):
    Sum = 0 

    for i in range (2,No,2):
        Sum = Sum + i

    print("Sum of even elements:",Sum)

def SumOdd(No):
    Sum = 0 

    for i in range (1,No,2):
        Sum = Sum + i
        
    print("Sum of odd elements:",Sum)

def main():

   SumEven(180000000)
   SumOdd(270000000)

    

if __name__ == "__main__":
    main()    

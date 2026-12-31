"""
Q2.Write a program which accept one number and display below pattern 

Input : 5 
output: *  *  *  *  * 
        *  *  *  *  * 
        *  *  *  *  * 
        *  *  *  *  * 
        *  *  *  *  * 
"""
def Display():

    No = int(input("Enter a Number :"))

    for i in range(No):

        for j in range(No):
            print("*", end=" ")
        print()    
        
def main(): 

    Display()

if __name__ == "__main__":
    main()
"""
Q6.Write a program which accept one number and display below pattern 
Input: 5
output : *  *  *  *  *
         *  *  *  * 
         *  *  * 
         *  * 
         * 
"""
def Display():

    No = int(input("Enter a Number : "))

    for i in range(No, 0, -1):

        for j in range(i):
            print("*", end="  ")
        print()

def main():

    Display()

if __name__ == "__main__":
    main()
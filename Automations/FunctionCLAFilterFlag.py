# This program performs division with command line argument validation
import sys

def main():

    # Check if no command line arguments are provided
    if (len(sys.argv) == 1):
        print("Unable To Proceed")
        print("Use --h for getting help")
        print("Use __u getting the usage of automation script")
        return
    
    # Check whether exactly two arguments are provided
    if (len(sys.argv) != 3):
        print("Invalid no of Arguments ")
        return
    
    # Accept first argument and convert it into integer
    No1 = int(sys.argv[1])

    # Accept second argument and convert it into integer
    No2 = int(sys.argv[2])

    # Divide first number by second number
    Ans = No1 / No2

    # Display the division result
    print("Division is :",Ans )

# Starter Function
if __name__ == "__main__":
    main()

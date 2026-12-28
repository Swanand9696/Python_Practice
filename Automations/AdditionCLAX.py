# This program performs addition of two numbers using command line arguments
import sys

def main():

    # Accept first argument and convert it into integer
    No1 = int(sys.argv[1])

    # Accept second argument and convert it into integer
    No2 = int(sys.argv[2])

    # Add both numbers
    Ans = No1 + No2

    # Display the addition result
    print("Addition is :",Ans)


# Starter Function
if __name__ == "__main__":
    main()

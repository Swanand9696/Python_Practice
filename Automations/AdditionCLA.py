# This program performs string concatenation using command line arguments
import sys

def main():

    # Accept first command line argument as a string
    No1 = sys.argv[1]

    # Accept second command line argument as a string
    No2 = sys.argv[2]

    # Join both strings using the + operator
    Ans = No1 + No2

    # Display the concatenated result
    print("Addition is ",Ans)     # Concatenation


# Starter Function
if __name__ == "__main__":
    main()

# Import sys module to accept command line arguments
import sys

# Main function to perform division
def main():

    # Accept first number from command line
    No1 = int(sys.argv[1])

    # Accept second number from command line
    No2 = int(sys.argv[2])

    # Divide first number by second number
    Ans = No1 / No2

    # Display division result
    print("Division is :",Ans)

# Starter function to start program execution
if __name__ == "__main__":
    main()

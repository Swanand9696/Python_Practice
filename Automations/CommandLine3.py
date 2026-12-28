# This program displays the number and data type of command line arguments
import sys 

def main():

    # Print the total number of command line arguments
    print(len(sys.argv))

    # Print the data type of sys.argv
    print(type(sys.argv))


# Starter Function
if __name__ == "__main__":
    main()

# This program prints the Python file name and command line arguments
import sys 

def main():
    
    # Print the name of the Python file
    print(sys.argv[0])

    # Print the second command line argument
    print(sys.argv[2])

    # Print the third command line argument
    print(sys.argv[3])


# Starter Function
if __name__ == "__main__":
    main()

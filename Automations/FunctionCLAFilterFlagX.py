# This program performs division with Help and Usage flags
import sys   

def main():

    # Check if no command line arguments are provided
    if(len(sys.argv)==1):
       print("Unable To Proceed")
       print("Use --h for getting help")
       print("Use --u for getting the usage of automation script")
       return
    
    # Check if only one argument is provided
    if (len(sys.argv)==2):

       # Display help information
       if(sys.argv[1] == "--h" or sys.argv[1] == "--H" ):
          print("for Division enter 2 numbers seperated by space")
          print(f"Example:python{sys.argv[0]} 21 7")
          return

       # Display usage information
       elif(sys.argv[1] == "--u" or sys.argv[1] == "--U" ):
          print(f"Usage:python{sys.argv[0]} 21 7")
          print("First argument : Any integer")
          print("Second argument : Any integer")
          return
         
       # Display message for an invalid flag
       else:
          print("Invalid Flag : use either --h or --u")

    # Check if exactly two numbers are provided
    if (len(sys.argv) != 3):
       print("Invalid no of arguments")
       return

    # Display automation system heading
    print("-"*39)
    print("---- Marvellous Automations System ----")
    print("-"*39)
    
    # Accept first number from command line
    No1 = int(sys.argv[1])

    # Accept second number from command line
    No2 = int(sys.argv[2])
    
    # Perform division of two numbers
    Ans = No1 / No2

    # Display division result
    print("Division is  :",Ans)

    # Display thank you message
    print("-"*35)
    print("------------ Thank You ------------")
    print("-"*35)

# Starter Function
if __name__ == "__main__":
  main()

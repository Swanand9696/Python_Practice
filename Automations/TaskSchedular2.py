# This program displays the current date and time and calls the Display function
import schedule
import datetime
import time

# Function to display Jay Ganesh message
def Display():
    print("Jay Ganesh...")


# Main function to execute the program
def main():

    # Display the current date and time
    print("Inside Task Schedular : ",datetime.datetime.now())

    # Call Display function
    Display()

# Starter Function
if __name__ == "__main__":
    main()

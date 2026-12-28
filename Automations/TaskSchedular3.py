# This program schedules the Display function to run every 5 seconds
import schedule
import datetime
import time 

# Function to display Jay Ganesh message
def Display():
    print("Jay Ganesh...")

# Main function to schedule the task
def main():

    # Display the current date and time
    print("Inside Task Schedular :",datetime.datetime.now())

    # Schedule Display function to execute every 5 seconds
    schedule.every(5).second.do(Display)

# Starter Function
if __name__ == "__main__":
    main()

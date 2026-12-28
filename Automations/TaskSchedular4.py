# This program executes the Display function every 5 seconds continuously
import schedule
import datetime
import time

# Function to display Jay Ganesh message
def Display():
    print("Jay Ganesh...") 

# Main function to schedule and execute the task
def main():

    # Display the current date and time
    print("Inside Task Schedular : ",datetime.datetime.now())

    # Schedule Display function to execute every 5 seconds
    schedule.every(5).seconds.do(Display)

    # Run the scheduler continuously
    while True:

        # Check and execute pending scheduled tasks
        schedule.run_pending()

        # Wait for 1 second before checking again
        time.sleep(1)

# Starter Function
if __name__ == "__main__":
    main()


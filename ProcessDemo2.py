# Import os module
import os

# User Defined Function
def Demo():

    # Display process ID inside function
    print("PID is :", os.getpid())

# Display process ID outside function
print("PID is :", os.getpid())

# Call Demo Function
Demo()

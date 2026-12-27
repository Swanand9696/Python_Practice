# Function to calculate sum of cubes
def SumCube(No):

    Sum = 0

    # Traverse numbers from 1 to No
    for i in range(1, No + 1):

        # Calculate cube and add to Sum
        Sum = Sum + (i ** 3)

    # Return final sum
    return Sum

# Call SumCube Function with large number
print(SumCube(50000000))

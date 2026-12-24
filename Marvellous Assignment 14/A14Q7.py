# Write A lambda function which accepts one number and returns True if it is divsible by 5 otherwise false

def main():
    
    Divisible = lambda No : No % 5 == 0

    Ans = Divisible(25)

    print("Divisible by 5",Ans)


if __name__ == "__main__":
    main()
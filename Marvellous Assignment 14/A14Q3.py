# Write a lambda function which accepts two numbers and returns maximum number 

def main():

    Maximum = lambda No1, No2 : No1 if No1 > No2 else No2

    Ans = Maximum(10, 20)

    print("Maximum Number is :", Ans)


if __name__ == "__main__":
    main()
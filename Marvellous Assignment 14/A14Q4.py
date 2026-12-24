# write a lambda function which accepts two numbers and returns minimum number

def main():
    Minimum = lambda No1,No2: No1 if No1 < No2 else No2

    Ans = Minimum(10,20)

    print("Minimum number is ",Ans)

if __name__ == "__main__":
    main()
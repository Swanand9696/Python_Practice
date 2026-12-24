#Write a lambda function which accepts three numbers and returns the largest number.

def main():
    
    Largest = lambda No1,No2,No3 : No1 if No1>No2 and No1 > No3 else No2 if No2 > No3 else No3

    Ans = Largest(10,10,30)

    print("Largest Number is :",Ans)
 
if __name__ == "__main__":
    main()
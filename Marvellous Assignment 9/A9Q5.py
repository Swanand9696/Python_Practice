# Write a program which accepts one number and checks wheather it is divisible by 3 and 5

def Divisible():

    num = int(input("Enter a Number :"))

    if (num % 3 == 0) and (num % 5 == 0):
        print("Number is Divisible by 3 and 5 ")

    else:
        print("Numbers are Not Divisible by 3 and 5 ")     

def main():
    Divisible() 

if __name__ == "__main__":
    main()
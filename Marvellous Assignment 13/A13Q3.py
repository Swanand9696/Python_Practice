# Write a program which accepts one number and checks wheather it is perfect number or not 

def ChkPerfect():

    num = int(input("Enter a Number :"))
    Sum = 0

    for i in range(1, num):
        if num % i == 0:
            Sum = Sum + i

    if Sum == num:
        print("Perfect Number")
    else:
        print("Not Perfect Number")

def main():
    ChkPerfect()

if __name__ == "__main__":
    main()
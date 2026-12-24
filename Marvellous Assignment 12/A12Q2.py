# Write a Program Which Accepts One number and Prints its factors

def Factors():

    num = int(input("Enter a Number :"))

    for i in range(1, num + 1):
        if num % i == 0:
            print(i)


def main():
    Factors()


if __name__ == "__main__":
    main()
# Write a Program which accepts one number and prints multiplication table of that number 

def Table():

    num = int(input("Enter a Number :"))

    for i in range (1,11):
        print(num * i)

def main():
    Table()

if __name__ == "__main__":
    main()  
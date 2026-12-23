# Write a program which accept one number and prints all even number till that number.

def EvenNumbers():

    num = int(input("Enter A number : "))

    for i in range (2 ,num+1,2):
        print(i)
   

def main():
    EvenNumbers()

if __name__ == "__main__":
    main()
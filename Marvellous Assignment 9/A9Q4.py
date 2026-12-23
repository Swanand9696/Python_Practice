# Write a Program Which accepts one number and prints cube of that number 

def Cube():

    num = int(input("Enter a Number :"))
    result = num * num * num 
    print("cube of the number",result)
    


def main():
    Cube()

if __name__ == "__main__":
    main()
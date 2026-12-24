# Write a Program which accepts one character and checks wheather it is vowel or Consonant

def CheckVowel():

    ch = input("Enter a Character :")

    if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
        print("It is Vowel")

    else:
        print("it is Consonant ")    


def main():
    CheckVowel()

if __name__ == "__main__":
    main()
def chk(ch):
    if len(ch) == 1 and ch.isalpha():
        if ch.lower() in "aeiou":
            print(f"{ch} is a Vowel")
        else:
            print(f"{ch} is a Consonant")


def main():
    ch=input()
    chk(ch)
    

if __name__=="__main__":
    main()
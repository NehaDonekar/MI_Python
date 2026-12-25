def rev(No):
    flag=False
    res=No[::-1]
    if res==No:
        print("It is Palindrome")
    else:
        print("It is not Palindrome")       
    

def main():
    No=input()
    rev(No)
    
    

if __name__=="__main__":
    main()
def multiplication(No1,No2):
    ans=No1*No2
    return ans

def main():
    val1=int(input("Enter 1 value: "))
    val2=int(input("Enter 2 value: "))
    
    res=multiplication(val1,val2)
    print("multiplication is",res)

if __name__== "__main__":
    main()

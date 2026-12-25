def chk(No):
    flag=False
    for i in range(2,No):
        if (No % i) == 0:
            flag = True
    if flag:
        print(No, "is not a prime number")
    else:
        print(No, "is a prime number")
            
def main():
    No=int(input("Enter No. : "))
    res=chk(No)
    print(res)
    
    

if __name__=="__main__":
    main()           
            
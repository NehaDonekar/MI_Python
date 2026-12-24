def chkGreater(No1,No2):
    if No1>No2:
        return No1
    else:
        return No2

def main():
    No1,No2=map(int,input("Enter two no. : ").split())
    Ans=chkGreater(No1,No2)
    print(Ans)
    
if __name__=="__main__":
    main()    
    
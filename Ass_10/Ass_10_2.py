def sum(No):
    count=0
    for i in range(No+1):
        if i<=No:
            count=count+i
    return count
    
def main():
    No=int(input("Enter No. : "))
    res=sum(No)
    print(res)

if __name__=="__main__":
    main()
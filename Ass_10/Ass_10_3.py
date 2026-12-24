def table(No):
    mul=1
    for i in range(1,No+1):
        if i<=No:
            mul=mul*i
    return mul   
    
def main():
    No=int(input("Enter No. : "))
    res=table(No)
    print(res)

if __name__=="__main__":
    main()
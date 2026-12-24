def table(No):
    even=0
    
    for i in range(1,No+1):
        if i%2==0:
            print(i)
        
def main():
    No=int(input("Enter No. : "))
    table(No)

if __name__=="__main__":
    main()
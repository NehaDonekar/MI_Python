def operation(No1,No2):
    print(No1+No2)
    print(No1*No2)
    print(No1/No2)
    
def main():
    No1,No2=map(int,input().split())
    operation(No1,No2)

if __name__=="__main__":
    main()
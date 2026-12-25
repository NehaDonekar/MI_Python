def chek(No):
    str(No) # type
    count=0
    for i in No:
        count=count+int(i)
    return count    
    

def main():
    No=input()
    res=chek(No)
    print(res)
    

if __name__=="__main__":
    main()
def isDivisible(No):
    if No%3==0 and No%5==0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible")

def main():
    No=int(input())
    res=isDivisible(No)
    print(res)
    

if __name__=="__main__":
    main()
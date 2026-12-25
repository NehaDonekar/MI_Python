def area(l,b):
    return l*b

def main():
    l,b=map(int,input().split())
    res=area()
    print(res)

if __name__=="__main__":
    main()
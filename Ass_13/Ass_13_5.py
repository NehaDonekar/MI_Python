def res(marks):
    if marks<=50:
        print("Fail")
    elif marks<=60 and marks>=50:
        print("Second class")
    elif marks<=75 and marks>=60:
        print("Fist class")
    else:
        print("Distinct")       

def main():
    marks=int(input())
    res(marks)

if __name__=="__main__":
    main()
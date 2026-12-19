
import sys
def Add(No1,No2):
    Return=No1+No2
    return Return



def main():
    Value1=int(input("Enter First Number:"))
    Value2=int(input("Enter Second Number:"))
    Ans=Add(Value1,Value2)
    print(Ans)
    print("printing for Enetred VAlue1")
    print(type(Value1))
    print(id(Value1))
    print("Size of Value1 is:",sys.getsizeof(Value1))

if(__name__=="__main__"):
    main()

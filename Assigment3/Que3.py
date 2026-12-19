# Funtion With Paramater
''' When we pass Arguments to Function and when Function accept the 
paramater is call function with paramaters ex:-'''

def Add(No1,No2):
    Return=No1+No2
    return Return


def main():
    Value1=int(input("Enter First Number:"))
    Value2=int(input("Enter Second Number:"))

    Ans=Add(Value1,Value2)
    print(Ans)

if(__name__=="__main__"):
    main()



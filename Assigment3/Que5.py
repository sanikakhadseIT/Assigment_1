''' Print():- print Does not return any value it directly print into function
    return:- return returns the when we call at the time of callin function outside'''

def Toprint():
    print("Jay Ganesh")

def Toreturn(No1):
    x=No1
    return x
def main():
    value=int(input("Enter a Number"))
    x=Toreturn(value)
    print(x)

    Toprint()

    

if(__name__=="__main__"):
    main()


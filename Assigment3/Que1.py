'''
what is user Defined Function?
Ans: A user defined Function is a block of code 
that user creats by him/her self
'''

#Write a Function to accept two numbers and Display their multiplication

def Multiplication(No1,No2):
    Return=0
    Return=No1*No2
    return Return


def main():

  Value1=int(input("Enter !st Number:"))
  Value2=int(input("Enter 2nd Number:"))
  Ans=Multiplication(Value1,Value2)
  print("Multipliction is:",Ans)



if __name__=="__main__":
    main()

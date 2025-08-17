

#print(),input(),max(),min(),len(),sorted(),type(),id(),range(),
#int(),float(),bool(),str(),list(),tuple(),set(),dict() etc
#all are the builtin functions

#If we are unable to perform task using built-in functions then we
#can define our own functions i.e user defined functions using def keyword

#print(dir(__builtins__))
#ex: To compute simple interest

def interest():
    p=int(input("Enter the principle Amount:"))
    t=float(input("Enter the time period:"))
    r=float(input("Enter the rate of interest:"))
    si=(p*t*r)/100
    print("SIMPLE INTEREST=",si)
interest()





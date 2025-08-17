import test.demo.samp1 as s1
import test.demo.samp2 as s2
import test.samp3 as s3
import math as m
w=s1.x+s2.y+s3.z

def compute():
    s1.display()
    s2.show()
    s3.display2()
    print("w=",w)
    print("pi=",m.pi)
    print("sqrt=",m.sqrt(16))
compute()
    

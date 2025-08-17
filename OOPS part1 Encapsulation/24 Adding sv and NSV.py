
#Adding attributes to a class
#Adding arttributes to a object

#Adding SV's to the class from outside the class
#Adding NSV to the object

class sample:
    a=10           #Stativ variable
    def display(self):
        self.b=20  #NSV
        print("a=",sample.a)
        print("b=",self.b)
#End of the class
s1=sample() #Object creation stmt

#Printing SV(a) from outside the class
print("a=",sample.a)

#Adding a new sv(c) to the class from outside the class
sample.c=30
print("c=",sample.c)

#Printing NSV(b) from outside the class
s1.display()
print("b=",s1.b)

#Adding a new NSV(d) to the object(s1)
s1.d=40
print("d=",s1.d)

#Creating one more object(s2)
s2=sample()

s2.display()

print("b=",s2.b)
#print("d=",s2.d)#Error--->bcoz 'd' is a NSV which is added to object s1 only
#                          s2 cannot access

#adding a new NSV(e) to the object(s2)
s2.e=50
print("e=",s2.e)

#Total NSV's---->b,d,e
#S1 can access-->b,d
#s2 can access-->b,e

#Removing attributes from the class and object
#Removing a SV(a) from the class using del
del sample.a
#print("a=",sample.a)
print("C=",sample.c)

#Removing a NSV(b) from the  object s1
del s1.b
#print("b=",s1.b)
print("b=",s2.b)

#Note: del can remove a SV and NSV,but del cannot remove a object











      

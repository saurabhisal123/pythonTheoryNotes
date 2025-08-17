

class sample:
    a=10#Static variable
    b=20#  "    "
    
    def display(self):
        self.x=30 #NSV
        self.y=40 #NSV
        c=30       #Local variable
        print("a=",sample.a)
        print("b=",sample.b)
        print("x=",self.x)
        print("y=",self.y)
        print("c=",c)
        print(self)
    def show(self):
        print("a=",sample.a)
        print("b=",sample.b)
        print("x=",self.x)
        print("y=",self.y)
        #print("c=",c)
#End of the class
s1=sample()
print(s1) #prints the object address
s1.display() #This s1 address is stored within the self of display
             #using that self only, we are creating NSV
s1.show()

#Accessing SV from outside the class--->usigng classname
print("a=",sample.a)
print("b=",sample.b)

#Accessing NSV from outside the class--->using object(ref.variable)
print("x=",s1.x)
print("y=",s1.y)

'''
1.How to define NSV----->within the class within the method------>using self
2.How to access NSV within the class------>using self
3.How to access NSV from outside the class------>using object
4.who initializes the NSV----------------------->object
5.if there are 2 objects
  how many times memory allocated to NSV-------->2times
6.does every object has its own NSV's ---------->yes


==q)why NSV should be defined within the method only?
q)what happens if we define NSV outside the method?

q)how NSV's and objects are related?

Ans: object address------>passed to self of a method---->
     and using that self only we  initialize NSV
     If NSV defined outside the method, the non-static variables cannot get the
     address of the object---> and NSV cannot be created.
'''




        
        

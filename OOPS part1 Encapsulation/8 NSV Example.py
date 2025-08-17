

class sample:
    a=10  #Static variable
    b=20  #Static variable
    def display(self):
        self.x=30
        self.y=40
        print("a=",sample.a)
        print("b=",sample.b)
        print("x=",self.x) #NSV's can be accessed by all the methods
        print("y=",self.y)
    def show(self):
        print("a=",sample.a)
        print("b=",sample.b)
        print("x=",self.x) #NSV's can be accessed by all the methods
        print("y=",self.y)
        
#end of the class
s1=sample() #object creation stmt
print("a=",sample.a)
print("b=",sample.b)
s1.display() #If method is called then only NSV's are created and initialized
             #here this s1 address is stored within the self of display method
            #using that self only NSV's are created and initialized
            #without calling a method NSV's cannot be initialized
print("x=",s1.x)
print("y=",s1.y)
s1.show()

s2=sample()
s2.display()
print("x=",s2.x)
print("y=",s2.y)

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





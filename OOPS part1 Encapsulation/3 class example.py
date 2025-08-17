
class sample:
    """sample class"""
    x=10 #Static variable
    y=20 #   "     "
    def display(self):  #whichever object is calling this display() method
                        #then that object address is stored within self
        print("x=",sample.x)
        print("y=",sample.y)
    def show(self):
        print("x=",sample.x)
        print("y=",sample.y)
#End of the class
#To access the class members,we require object
#syntax for creation of object
#objectname=classname()
s1=sample()#Object creation stmt,here internally object is created and that
        #object address is stored by a variable called reference variable(s1)
s1.display()#this s1 address is stored within the self of display
s1.show()#this    "      "        "               self of show

#Accessing static variables using class name from outside the class
print("x=",sample.x)
print("y=",sample.y)

#Accessing static variables using object
print("x=",s1.x)
print("y=",s1.y)



        
        
        
    

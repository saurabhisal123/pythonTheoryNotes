

#Defining multiple methods within the class 
#modifying the values of static variables using a method

class test:   
    """sample class"""
    x=10 #static variable
    y=20 #static variable
    print(x)
    print(y)
    def m1(self):
        print(test.x)#s.v accessed using classname 
        print(test.y)
        #modifying values of x and y
        test.x=30
        test.y=40 #these changes are affected in other method also
    def m2(self):
        print(test.x)
        print(test.y)
#end of class
t1=test() #object creation stmt ,here internally object is created and its
          #address is stored by a variable called reference variable(t1)
print(t1) #prints the object address
t1.m2() #x=10 ,y=20
t1.m1()#prints the values of x and y and modifies the values #x=10 y=20
t1.m2()#prints the modified values x=30 y=40
t1.m1()#x=30 y=40

#Static variables are no way related to objects
#Static variables always takes the modified values

#Note: If u modify a static variable then the changes will be reflected in all
#the methods and all the objects
#always the modified or updated static variable values will be considered

t2=test()  #creating another object
print(t2)
t2.m2() #x=30 y=40
t2.m1() #x=30 y=40
#modifying SV's from outside the class
test.x=50  #Modifying SVs from outside the class
test.y=60

print("x=",test.x) #x=50
print("y=",test.y) #y=60
t1.m2()      #x=50 y=60
t1.m1()      #x=50 y=60
t1.m2()      #x=30 y=40







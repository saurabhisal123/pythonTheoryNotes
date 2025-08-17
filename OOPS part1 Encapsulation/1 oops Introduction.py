

#Object-Oriented Programming(OOP):
--------------------------------
-OOP provides
            -Security
            -re-usability and
            -flexibility

#Why to go for Object-Oriented programming
#Drawbacks of functional programming
  cid=101
  cname="Ajay"  ------>customer data
  accno=30987640
  bal=90000

  eid=101
  ename="Rahul" ------>Empdata
  salary=60000
  desig="Manager"

  def deposit():
      ........
      .......    ------->Customer functions
  def withdraw():
      ........
      ........

  def tax():
      ......
      ......    -------->Empfunctions
  def netsal():
      .......
      .......

 here All the global variables can be accessed by all the functions,there is no security,
 so to provide security we go for OOP
 
#Features of OOP:
    1.Encapsulation
    2.Abstraction
    3.Inheritance
    4.Polymorphism

#1.Encapsulation: combining data(variables) + methods(functions)

 Q)Why we need to combine data and methods???


  Here all the customer and emp variables are global variables which can be
  accessed by all the functions ,but actually customer variables should be
  accessed only by customer functions and emp variables should be accessed
  only by emp functions

  so we need to make customer variables available to customer functions only
  and we need to make emp variables available to emp functions only.

  so we group or combine customer variables and customer functions as one group

  similarly we group or combine emp variables and emp functions as one group

#  Encapsulation: It is the process of grouping or binding related data(variables)
#                 along with its functions(methods)


  Encapsulation is implemented by using a class.

  in the above example,we have 2 groups----->1)customer group------->variables
                                                                          +
                                                                       methods
                                                                       
                                             2)Emp group ----------->variables
                                                                         +
                                                                       methods

 In the above example,we have 2 groups,these 2 groups are represented by 2classes
 class customer   
 and
 class emp

# Class :A Class is a structure which groups related data(variables) along with
         with its functionalities(methods)

         class is a collection of variables and methods
         within the class,we see 2 types of variables
         1)Static variables(sv)
         2)Non-static Variables(NSV)

#Syntax for defining a class
class classname:
    """doc string"""
    variables
    .........
    .........
    methods
    ........

document string is just like a comment-->it says about the functionality of a
class i.e what is the class meant for

========================================================
#object: object is an instance of a class

#syntax for creating object:
objectname=classname()
ex:  e1=emp()
     c1=customer()
class is a collection of similar objects

we can create 'n' no of objects
class is executable
#ex:
class employee:
    """class representing employee details """
    eid=input(.......)
    ename=input(......)
    sal=input(.......)
    desig=input(.....)
    company=input(......)
    company_address=input(....)
    def tax():
        .....
        .....
    def netsal():
        .....
        .....
#end of the class
#creating objects for the class
emp1=employee() #1st object
emp2=employee() #2nd object
emp3=employee() #3rd object

here emp1,emp2,emp3 are the objects of the class employee
The above class employee is re-used by 3 objects

each object will have its own eid,ename,sal,desig


#--------------------------------------------------------------------------------------------
#Static Variables and Non-static variables:

#within the class, we can represent data using
i.static variables.
ii.non static variables#

#when to go for Static variables and when to go for Nonstatic variables

#Static variables: object to object if data is common, go with Static variables

#Non-static variables:object to object if data is changing,go for Non-static variables

ex:
    eid------>NSV
    ename---->NSV
    sal ----->NSV
    desig---->NSV
    company-->SV
    company_address--->SV
    

#            Static Variables                 Non-Static variables
#            ----------------                 --------------------
 1.object to object ,data is common          1.object to object, data is changing

 2.defined within class,outside the methods  2.defined withinthe class and within the methods
                                               p=20 ------------->global variable
  class sample:                                class test:
                                                    x=10  ------->SV
       x=10        #SV                              def display(self):
      def show(self): #Method                               self.y=20     #NSV
          print("hello")                                         z=30     #Local varible

 3.intitialized only once                    3.if 'n' objects are there then
   i.e memory allocated only once              'n' no of times they are initialized or
                                               'n' no of times memory allocated.
  ex:company="TCS"                            #ex:
                                               emp1.eid=101
                                               emp2.eid=102
                                               emp3.eid=103
                                               
 4.Here object is no way required            4.Object is used to intitialize a NSV
                                               object allocates memory to NSV
                                            
                                                      objname.NSV=value
                                               ex:    emp1.eid=101

  5.within the class (or)               5.we access NSV,within the class using self
    from outside the class,              we access NSV,outside the class using objectname
    we access SV always using classname         ex:  print(e1.ename)
    ex: print(employee.company)

#----------------------------------------------------------------------------------------------
#Diff b/w function and a method

             Function                                  Method
             --------                                  ------
1. Function always defined outside the class 1.Method always defined within the class

2. Function doesnt have self argument        2.Method should have self as a argument
                                                     ex: def compute(self):
                                                              stmt1
                                                              stmt2
                                                              .
                                                              .
3.Function called normally using functioncall 3.Method always called using a object
  ex:  display()                                     ex:  emp1.display()
                                                          emp1.tax()
                                             without object we cannot call a method
                                             #ex:   string.upper()
                                                    string.lower()
                                                    list.append(60)
#--------------------------------------------------------------------------------------------
                      









                                               






























       







         

                                                                       
          

  
  

  

  
  



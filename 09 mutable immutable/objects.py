
#There are 2 types of objects in python

#1.Immutable objects:
'''
    -Objects which doesnt allow to change or modify its content are
     called as Immutable object
     ex: All fundamental DAtatypes and tuples
'''
#2.mutable objects
'''
   -objects which allow to change or modify its content are called as
    mutable objcts
    ex: lise,set and dictionary
'''
#ex:1
x=[10,20,30,40,50]
print(x,id(x))
x[1]=25
print(x,id(x))

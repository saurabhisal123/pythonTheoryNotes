

#Arbitrary arguments or variable length arguments:

#here during fn call,we can specify more no of parameter values than
#specified in the fn definition.

#A asterisk (*) is placed before the variable name that holds
#multiple values,which is always of tuple type

def display(name,*marks):  #fn def   #here marks is the arbitrary arguments
    print(name,type(name))
    print(marks,type(marks))
    for p in marks:
        print(p)
display("Blake",75,65,90)  #fn call

print("\n\n\n")

#----------------------------------------------------------------------------------------------















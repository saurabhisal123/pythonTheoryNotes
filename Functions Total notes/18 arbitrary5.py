
#Arbitrary arguments

def display(name,*marks,**details):    #*---->tuple  **----->dictionary
    print(name,type(name))
    print(marks,type(marks))
    print(details,type(details))

display("Ajay",90,70,80,age=25,city="hyd")
display("Rahul",70,50,80,height=6.3,weight=90)



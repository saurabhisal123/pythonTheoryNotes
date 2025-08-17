

#non-default and defaulr arguments

def display(name,city="pune"):
    print(name,city)

#display()
display("Ajay")
display("Blake","chennai")

#Default and non-default arguments
"""
def show(name="Amar",city):
    print(name,city)

#show()
show("pune")
show("Ajith")
"""
#Note:After default arguments we cannot specify non-default arguments
#     but after non-default arguments,we can specify default arguments

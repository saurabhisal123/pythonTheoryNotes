

# creating dictionary elements

x={"Kohli":90,"Rohith":65,"Rahul":35}  # homogeneous keys(string type),homogeneous values(int type)
print(x)
print(type(x))
print(len(x))


y={"height":5.5,1:"male",0:"female"} #heterogeneous keys and heterogeneous values
print(y)
print(type(y))
print(len(y))

x=10
x=20
print(x)
z={"ECE":90,"CSE":120,"IT":60,"EEE":60,"CSE":60} #duplicate keys are not allowed,but values are allowed.
print(z)
print(type(z))
print(len(z))



x={"a":20,"b":5,"a":10,"b":15,"a":3,"c":(20,30)}
print(x,len(x))
print(x['a'])  #if we pass the key----->we get the value
print(x['b'])
print(x['c'])

p={"x":100,"y":200,"y":400,"x":300}
print(p,len(p))

details={"name":"Ajay","age":25,"height":6.2}
    
print(details)
print(type(details),len(details))

#Accessing the values of a dictionary 
print(details["name"])
print(details["age"])
print(details["height"])

details={"name":"Ajay","age":25,"height":6.2}

for p in details:
    print(p,type(p))

#printing values using for loop
for p in details:
    print(details[p],type(details[p]))

#printing both keys and values
for p in details:
    print(p,":",details[p])













#zip():for merging 2 lists

emps=["Ajay","Miller","Rohith","Amar","James","John"]

sals=[50000,70000,60000,90000,40000,30000]

#Now merging both the lists using zip() function

x=zip(emps,sals)
print(x,type(x))

y=list(x)
print(y,type(y))

#Now converting to dictionary
z=dict(y)
print(z,type(z))




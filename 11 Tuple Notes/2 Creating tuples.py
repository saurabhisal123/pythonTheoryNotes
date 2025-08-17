#Creating tuples

x=(10,20,30,40,50)               #Homogeneous tuple
print(x)
print(type(x)) 
print(id(x))
print(len(x)) 

y=(101,"Blake",70890.70,"pune")    #Heterogeneous tuple
print(y)
print(type(y))
print(len(y))

z=10

z=10,20,30
print(z)
print(type(z))
print(len(z))

cities="hyd","pune","mumbai","chennai"
print(cities,type(cities),len(cities))


w=("python")#If there is only one element within the parenthesis then it is not atuple.
print(w,type(w),len(w))

p=("python",)
print(p,type(p),len(p))


q=(10)
print(q,type(q))

r=(10,)
print(r,type(r),len(r))

s1=10
print(s1,type(s1))

s2=10,
print(s2,type(s2),len(s2))

x=([10,20,30])
print(x,type(x),len(x))

x=([10,20,30],[40,50])
print(x,type(x),len(x))
print(len(x[0]))
print(len(x[1]))
print(x[0][1])

y=({10,20,30,40,50,40})
print(y,type(y),len(y))


x=[10]
print(x,type(x),len(x))
#-------------------------------------------------------------------------------------------



































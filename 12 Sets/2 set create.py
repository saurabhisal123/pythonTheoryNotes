
#creating set object
x={10,20,30,40,50}  #homogeneous elements
print(x)
print(type(x))
print(len(x))

y={501,6.1,True,"hello"} #heterogeneous elements
print(y)
print(type(y))
print(len(y))

z={10,20,30,(30,40,50,60)}  # only immutable elements are allowed within the set
print(z)
print(type(z))
print(len(z))
#----------------------------------------------------------------------------------

c={10,20,10,20,30} #duplicate elements will be eliminated
print(c)
print(len(c))

'''d={{10,20,30},{40,50,60},{70,80,90}} # sets within set are not allowed
print(d)'''













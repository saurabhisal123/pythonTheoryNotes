
#map(): For each element transformation
"""
map function also takes 2 arguments
1.Lambda function
2.Iterable type like list
"""

#ex:1
list1=[10,20,30,40,50]
#Task:adding 5 to each element of list
res1=list(map(lambda x:x+5,list1))
print(res1)

#ex:2
emps=[[101,'miller',10000,'m',11,'hyd'],
      [102,'blake',20000,'m',12,'pune'],
      [103,'sita',30000,'f',11,'hyd'],
      [104,'sony',40000,'f',12,'pune'],
      [105,'james',50000,'m',13,'hyd']
     ]

#Task 1:Adding 5000 to the salary of each employee as bonus
res2=list(map(lambda x:[x[0],x[1],x[2]+5000,x[3],x[4],x[5]],emps))#here x is each element of list of type list
print(res2)
print("\n")

#Task 2: Transform each empname to start with uppercase alphabet
res3=list(map(lambda x:[x[0],x[1].title(),x[2],x[3],x[4],x[5]],emps))#here x is each element of list of type list
print(res3)
print("\n")

#Task 3: Transform--------->"m"------>"male"
#                           "f"------>"female"
res3=list(map(lambda x:[x[0],x[1],x[2],"male" if(x[3]=='m') else "female",x[4],x[5]],emps))#here x is each element of list of type list
print(res3)
print("\n")












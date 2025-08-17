

#filter(): For filtering data based on condition
"""
filter function takes 2 arguments
1.Lambda function
2.Iterable type like list
"""
#ex:
list1=[10,20,30,40,50,60]
#Task :Filter those elements whose value >30

res1=list(filter(lambda x:x>30,list1)) #here x is each element of list of type int
print(res1,type(res1))

#ex:2
emps=[[101,'miller',10000,'m',11,'hyd'],
      [102,'blake',20000,'m',12,'pune'],
      [103,'sita',30000,'f',11,'hyd'],
      [104,'sony',40000,'f',12,'pune'],
      [105,'james',50000,'m',13,'hyd']
     ]
#Task1: Filter those emps who belongs to the city "hyd"
hyd_recs=list(filter(lambda x:x[5]=='hyd',emps)) #here x is each element of type list
print(hyd_recs)
print("\n")
#Task2 :Filter only male emp records
male_recs=list(filter(lambda x:x[3]=='m',emps))
print(male_recs)
print("\n")

#Task3: Filter those emps whose sal>30000
res2=list(filter(lambda x:x[2]>30000,emps))
print(res2)
print("\n")
#we can also provide multiple conditions
#Task4:Filter those whose sal>20000 and dno is 12
res3=list(filter(lambda x:x[2]>20000 and x[4]==12,emps))
print(res3)























    

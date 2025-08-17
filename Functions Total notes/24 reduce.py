
#reduce(): For cummulative operations
"""
reduce function also takes 2 arguments
1.Lambda function
2.Iterable type like list
"""
#ex:1
list1=[1,2,3,4,5,6]
#Task:To compute sum of list elements
from functools import reduce
res1=reduce(lambda x,y:x+y,list1)
print(res1)
#o/p:
#(((((1+2)+3)+4)+5)+6)=21


#ex:2 To find the largest element of a list
res2=reduce(lambda x,y:x if(x>y) else y,list1)
print(res2)





















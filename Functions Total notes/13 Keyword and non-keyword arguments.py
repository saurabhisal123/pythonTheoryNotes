
#Keyword and Non-keyword arguments

#Keyword arguments:During function call, with paramter name, passing value

#non-keyword arguments :During function call,without parameter name,passing value

def emp(eid,ename,sal,dno,city="pune"):
        print(eid,ename,sal,dno,city)

emp(101,"Ajay",50000,11,"chennai")#Non-keyword arguments
emp(sal=60000,dno=12,eid=102,ename="Ajith",city="mumbai")#Keyword arguments
emp("Rahul",103,"chennai",70000,12) #Valid but not recommended
emp(104,"Amar",80000,dno=14,city="chennai")#Non-keyword and keyword arguments
#emp(eid=105,ename="Sanjay",sal=70000,13,"Delhi")
#Note :After keyword arguments,we cannot specify non-keyword arguments
#but after non-keyword arguments,we can specify keyword aguments
        

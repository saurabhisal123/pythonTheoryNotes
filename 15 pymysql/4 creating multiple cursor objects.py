
#creating multiple cursor objects
#cur1---->for creating table
#cur2---->for inserting data
#cur3---->for retrieving data
import pymysql
con=pymysql.connect(host="localhost",user="root",password="root",database="mydb78")

#creating cursor object(cur1) for creating table
cur1=con.cursor()
cur1.execute("create table emp(eid int,ename varchar(20),sal int,sex varchar(1),dno int)")
print("TABLE CREATED SUCCESSFULLY!!!")

#creating cursor objecr(cur2) for inserting data
cur2=con.cursor()
cur2.execute("insert into emp values(101,'Miller',10000,'m',11),(102,'Blake',20000,'m',12),(103,'priya',30000,'f',11),(104,'sony',40000,'f',12),(105,'James',50000,'m',13)")
con.commit()
print("DATA INSERTED SUCCESSFULLY!!!")

#creating cursor object(cur3) for retrieving data
cur3=con.cursor()
cur3.execute("select * from emp")

for row in cur3:
    print(row)

cur1.close()
cur2.close()
cur3.close()

con.close()

#we can perform all the above operations using single cursor object also
#when to go for multiple cursor objects-->means when you are dealing with
#2 diff tables
"""
cur1.execute("select * from employee")

cur1.execute("select * from customer")

for row in cur1:
    print(row)
It retrives only customer data

If you want both then say
cur1.execute("select * from employee")

cur2.execute("select * from customer")

here cur1--->Stores employee data
     cur2--->stores customer data
"""

























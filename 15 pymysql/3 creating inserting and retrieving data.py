#Create a table-->student in mysql
#insert data into the mysql table
#Retrieve data from mysql table
import pymysql

#Creating connection object
con=pymysql.connect(host="localhost",user="root",password="root",database="mydb78")

#Creating cursor object
cur1=con.cursor()
#creating a table
#cur1.execute("create table student(name varchar(20),rollno int,marks int)")
print("TABLE CREATED SUCCESSFULLY!!!!")

#inserting data into the table
cur1.execute("insert into student values('Ajay',501,90),('Rahul',502,80),('Rohith',503,70)")
con.commit() #for permanently saving
print("DATA INSERTED SUCCESSFULLY!!!")

#Retrieving data from the table
cur1.execute("select * from student")
#The output rows/recs are stored within the cur1 object

#Apply for loop and get one by one row/rec from the cur1 object
for row in cur1:
    print(row)

cur1.close()
con.close()













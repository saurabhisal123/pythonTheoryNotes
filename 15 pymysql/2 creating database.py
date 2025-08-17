
#write a python code to create a database(mydb78) within mysql

import pymysql

#Creating connection object
con=pymysql.connect(host="localhost",user="root",password="root")
#here con is the connection object

#Creating cursor object(cur1)
cur1=con.cursor()

cur1.execute("create database mydb78") #within execute method,we provide any
                                       #valid sql query
print("DATABASE CREATED SUCCESSFULLY!!!")

cur1.close()

con.close()

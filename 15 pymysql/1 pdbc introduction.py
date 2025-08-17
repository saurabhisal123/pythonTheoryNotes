#Python database connectivity(PDBC)

-Python to connect with any database,we require a module

-Python to connect with mysql------>we require a module called--->pymysql

-Python to connect with oracle---->we require a module called--->cx_Oracle

-Python to connect with sqlserver--->we require a module called-->pyodbc

#pymysql:

-Pymysql is an external module

#External module :A Module which is not part of python software,such a module i
#                 called as external module

These external modules,we need to download and install by using a component
called  pip

pip : preferred installer program

Pip is available within the installtion folder of python
i.e C:\python313\scripts\pip

#Installing pymysql module:

C:\Users\DELL>cd\

C:\>where python    
C:\Python313\python.exe
C:\Python312\python.exe
C:\Python311\python.exe
C:\Python38\python.exe
C:\Users\DELL\AppData\Local\Microsoft\WindowsApps\python.exe

C:\>cd python313\scripts

C:\Python313\Scripts>pip install pymysql

python to connect with mysql and to perform sql operations, we
require 2 objects

#1.connection object:
If we call connect() function by providing the following connection parameters
then connection object is created
The connection parameters are:
    1.host ---->localhost/remotehost(ip addresse)
    2.user ---->username of mysql
    3.password-->password of mysql
    4.database name-->internal database
ex:
import pymysql
con=pymysql.connect(host="localhost",user="root",password="root",database="mydb77")

here con is the connection object

#2.cursor objct:
if we pass cursor() method on the connection object(con) then cursor object
is created
cur1=con.cursor()  #here cur1 is the cursor object
cur1.execute("sql query")

within the cursor object(cur1),we have execute() method,within which we can
specify any valid sql query
































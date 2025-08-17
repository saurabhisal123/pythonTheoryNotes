#SQL (Structured Query Language)

-SQL is a language which is used by all databases
#CRUD Operations
#C-CREATE
#R-READ
#U-UPDATE
#D-DELETE
#Creating a database

mysql> create database mydb75;

mysql> use mydb75;
Database changed

mysql> show tables;
Empty set (0.03 sec)

#Creaing a table (emp)
mysql> create table emp(eid int,ename varchar(20),sal int,sex varchar(1),dno int);

#inserting data into table
mysql> insert into emp values(101,'Miller',10000,'m',11),(102,'Blake',20000,'m',12),(103,'priya',30000,'f',11),(104,'sony',40000,'f',12),(105,'James',50000,'m',13);

#Retrieving data
mysql> select * from emp;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 20000 | m    |   12 |
|  103 | priya  | 30000 | f    |   11 |
|  104 | sony   | 40000 | f    |   12 |
|  105 | James  | 50000 | m    |   13 |
+------+--------+-------+------+------+

#Retrieving specific columns
mysql> select ename,sal from emp;
+--------+-------+
| ename  | sal   |
+--------+-------+
| Miller | 10000 |
| Blake  | 20000 |
| priya  | 30000 |
| sony   | 40000 |
| James  | 50000 |
+--------+-------+

#=============================================================================
#update:
#updating the salaries of each emp by 10%

mysql> update emp set sal=sal+(sal*0.10);
Query OK, 5 rows affected (0.01 sec)


mysql> select * from emp;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 11000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | priya  | 33000 | f    |   11 |
|  104 | sony   | 44000 | f    |   12 |
|  105 | James  | 55000 | m    |   13 |
+------+--------+-------+------+------+

#updating the salaries of particular department(i.e dno=11) by 10%

mysql> update emp set sal=sal+(sal*0.10) where dno=11;


mysql> select * from emp;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 12100 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | priya  | 36300 | f    |   11 |
|  104 | sony   | 44000 | f    |   12 |
|  105 | James  | 55000 | m    |   13 |
+------+--------+-------+------+------+

#=============================================================================
#Delete:
#Delete ----James with eid=105

mysql> delete from emp where eid=105;
Query OK, 1 row affected (0.02 sec)

mysql> select * from emp;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 12100 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | priya  | 36300 | f    |   11 |
|  104 | sony   | 44000 | f    |   12 |
+------+--------+-------+------+------+

#=============================================================================
#Filtering using where clause

#Retrieve only those emps whose sal above 25000

mysql> select * from emp where sal>25000;
+------+-------+-------+------+------+
| eid  | ename | sal   | sex  | dno  |
+------+-------+-------+------+------+
|  103 | priya | 36300 | f    |   11 |
|  104 | sony  | 44000 | f    |   12 |
+------+-------+-------+------+------+

#Multiple conditions
#Retrieve those emps who belongs to department 12 and sal>20000

mysql> select * from emp where dno=12 and sal>20000;
+------+-------+-------+------+------+
| eid  | ename | sal   | sex  | dno  |
+------+-------+-------+------+------+
|  102 | Blake | 22000 | m    |   12 |
|  104 | sony  | 44000 | f    |   12 |
+------+-------+-------+------+------+

#=============================================================================
#Groupings and Aggregations:
#Various Aggregations--->sum(),avg(),max(),min(),count()
1.Single Grouping and Single Aggregation

2.Multi Grouping and Single Aggregation

3.Single Grouping and multiple Aggregations

4.Multi Grouping and Multiple Aggregations


#1.Single Grouping and Single Aggregation
o/p:
11 ---->totsal
12 ---->totsal
13 ---->totasl

mysql> select dno,sum(sal) from emp group by dno;
+------+----------+
| dno  | sum(sal) |
+------+----------+
|   11 |    48400 |
|   12 |    66000 |
+------+----------+

mysql> select dno,max(sal) from emp group by dno;
+------+----------+
| dno  | max(sal) |
+------+----------+
|   11 |    30000 |
|   12 |    44000 |
+------+----------+
2 rows in set (0.01 sec)

mysql> select dno,min(sal) from emp group by dno;
+------+----------+
| dno  | min(sal) |
+------+----------+
|   11 |    10000 |
|   12 |    22000 |
+------+----------+
2 rows in set (0.00 sec)

mysql> select dno,count(*) from emp group by dno;
+------+----------+
| dno  | count(*) |
+------+----------+
|   11 |        2 |
|   12 |        2 |
+------+----------+
2 rows in set (0.00 sec)

#=============================================================================
#2.Multi Grouping and Single Aggregation
#o/p: dnowise,sex wise--->totsal
        11     m------->totsal
        11     f------->totsal
        12     m------->totsal
        12     f------->totsal

mysql> select dno,sex,sum(sal) from emp group by dno,sex;
+------+------+----------+
| dno  | sex  | sum(sal) |
+------+------+----------+
|   11 | m    |    10000 |
|   12 | m    |    22000 |
|   11 | f    |    30000 |
|   12 | f    |    44000 |
+------+------+----------+
#=============================================================================
#3.Single grouping and multiple aggregation

O/p: dno  totsal  avgsal maxsal minsal count
      11    "        "      "      "     "
      12    "        "      "      "     "

mysql> select dno,sum(sal),avg(sal),max(sal),min(sal),count(*) from emp group by dno;
+------+----------+------------+----------+----------+----------+
| dno  | sum(sal) | avg(sal)   | max(sal) | min(sal) | count(*) |
+------+----------+------------+----------+----------+----------+
|   11 |    40000 | 20000.0000 |    30000 |    10000 |        2 |
|   12 |    66000 | 33000.0000 |    44000 |    22000 |        2 |
+------+----------+------------+----------+----------+----------+
#=============================================================================
#4.multi groupings and multiple aggregations

O/p: dno  sex  totsal  avgsal maxsal minsal count
      11   f      "        "      "      "     "
      11   m      "        "      "      "     "
      12   f      "        "      "      "     "
      12   m      "        "      "      "     "

mysql> select dno,sex,sum(sal),avg(sal),max(sal),min(sal),count(*) from emp group by dno,sex;
+------+------+----------+------------+----------+----------+----------+
| dno  | sex  | sum(sal) | avg(sal)   | max(sal) | min(sal) | count(*) |
+------+------+----------+------------+----------+----------+----------+
|   11 | m    |    10000 | 10000.0000 |    10000 |    10000 |        1 |
|   12 | m    |    22000 | 22000.0000 |    22000 |    22000 |        1 |
|   11 | f    |    30000 | 30000.0000 |    30000 |    30000 |        1 |
|   12 | f    |    44000 | 44000.0000 |    44000 |    44000 |        1 |
+------+------+----------+------------+----------+----------+----------+
#=============================================================================
#Creating a table from another table

mysql> create table emp2 like emp;

here we get only the table structure of emp,but not the data of emp

mysql> describe emp2;
+-------+-------------+------+-----+---------+-------+
| Field | Type        | Null | Key | Default | Extra |
+-------+-------------+------+-----+---------+-------+
| eid   | int         | YES  |     | NULL    |       |
| ename | varchar(20) | YES  |     | NULL    |       |
| sal   | int         | YES  |     | NULL    |       |
| sex   | varchar(1)  | YES  |     | NULL    |       |
| dno   | int         | YES  |     | NULL    |       |
+-------+-------------+------+-----+---------+-------+
5 rows in set (0.03 sec)

mysql> select * from emp2;
Empty set (0.01 sec)

#inserting data from one table to another table
mysql> insert into emp2 select * from emp

mysql> select * from emp2;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
|  104 | Priya  | 44000 | f    |   12 |
+------+--------+-------+------+------+

#=============================================================================
#TAble to Table copy
#CTAS :CREATE -TABLE-As-SELECT

mysql> create table emp3 as select * from  emp;

#here we get the table structure and table data

mysql> select * from emp;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
|  104 | Priya  | 44000 | f    |   12 |
+------+--------+-------+------+------+

#=============================================================================
#union--->merging 2 tables

mysql> create table empres as select * from emp2 union all select * from emp3;


mysql> select * from empres;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
|  104 | Priya  | 44000 | f    |   12 |
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
|  104 | Priya  | 44000 | f    |   12 |
+------+--------+-------+------+------+
#============================================================================
#Eliminating the duplicates---->distinct
mysql> select distinct * from empres;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
|  104 | Priya  | 44000 | f    |   12 |
+------+--------+-------+------+------+
#==============================================================================
#Alter:
#i)Adding new columns--->dname and designation
mysql> alter table emp2
    -> add dname varchar(10),
    -> add designation varchar(10);

mysql> select * from emp2;
+------+--------+-------+------+------+-------+-------------+
| eid  | ename  | sal   | sex  | dno  | dname | designation |
+------+--------+-------+------+------+-------+-------------+
|  101 | Miller | 10000 | m    |   11 | NULL  | NULL        |
|  102 | Blake  | 22000 | m    |   12 | NULL  | NULL        |
|  103 | Sony   | 30000 | f    |   11 | NULL  | NULL        |
|  104 | Priya  | 44000 | f    |   12 | NULL  | NULL        |
+------+--------+-------+------+------+-------+-------------+

#ii)Renaming a column using alter command
#Rename eid---->ecode
#       sal---->income
#       sex---->Gender

mysql> alter table emp2
    -> change column eid ecode int,
    -> change column sal income int,
    -> change column sex gender varchar(10);
Query OK, 0 rows affected (0.03 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> select * from emp2;
+-------+--------+--------+--------+------+-------+-------------+
| ecode | ename  | income | gender | dno  | dname | designation |
+-------+--------+--------+--------+------+-------+-------------+
|   101 | Miller |  10000 | m      |   11 | NULL  | NULL        |
|   102 | Blake  |  22000 | m      |   12 | NULL  | NULL        |
|   103 | Sony   |  30000 | f      |   11 | NULL  | NULL        |
|   104 | Priya  |  44000 | f      |   12 | NULL  | NULL        |
+-------+--------+--------+--------+------+-------+-------------+

#or using rename
mysql> alter table emp3
    -> rename column eid to ecode,
    -> rename column sal to income,
    -> rename column sex to gender;
Query OK, 0 rows affected (0.04 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> select * from emp3;
+-------+--------+--------+--------+------+
| ecode | ename  | income | gender | dno  |
+-------+--------+--------+--------+------+
|   101 | Miller |  10000 | m      |   11 |
|   102 | Blake  |  22000 | m      |   12 |
|   103 | Sony   |  30000 | f      |   11 |
|   104 | Priya  |  44000 | f      |   12 |
+-------+--------+--------+--------+------+
#------------------------------------------------------------------------------
#iii) dropping a particular column

mysql> alter table emp2
    -> drop column dname;

mysql> select * from emp2;
+-------+--------+--------+--------+------+-------------+
| ecode | ename  | income | gender | dno  | designation |
+-------+--------+--------+--------+------+-------------+
|   101 | Miller |  10000 | m      |   11 | NULL        |
|   102 | Blake  |  22000 | m      |   12 | NULL        |
|   103 | Sony   |  30000 | f      |   11 | NULL        |
|   104 | Priya  |  44000 | f      |   12 | NULL        |
+-------+--------+--------+--------+------+-------------+
#-----------------------------------------------------------------------------
#iv) Rename a table
mysql> alter table emp2
    -> rename to employee;
Query OK, 0 rows affected (0.05 sec)

mysql> select * from employee;
+-------+--------+--------+--------+------+-------------+
| ecode | ename  | income | gender | dno  | designation |
+-------+--------+--------+--------+------+-------------+
|   101 | Miller |  10000 | m      |   11 | NULL        |
|   102 | Blake  |  22000 | m      |   12 | NULL        |
|   103 | Sony   |  30000 | f      |   11 | NULL        |
|   104 | Priya  |  44000 | f      |   12 | NULL        |
+-------+--------+--------+--------+------+-------------+
4 rows in set (0.00 sec)

mysql> select * from emp2;
ERROR 1146 (42S02): Table 'mydb77.emp2' doesn't exist

#============================================================================
#Creating a table by copying data from other table of another database

mysql> create table emp6 as select * from mydb70.emp;

mysql> select * from emp6;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 11000 | m    |   11 |
|  102 | Blake  | 30000 | m    |   12 |
|  103 | Sony   | 33000 | f    |   11 |
|  104 | Sita   | 60000 | f    |   12 |
+------+--------+-------+------+------+

#===========================================================================
#dropping a table
mysql> drop table empres;
Query OK, 0 rows affected (0.07 sec)

mysql> select * from empres;
ERROR 1146 (42S02): Table 'mydb77.empres' doesn't exist

#=============================================================================
#Difference b/w delete Vs truncate Vs drop

#delete: deletes particular record/records
#        deletes particular row/rows

#ex: delete all the emp records who belongs to the dno 11

mysql> drop table empres;

mysql> select * from empres;
ERROR 1146 (42S02): Table 'mydb77.empres' doesn't exist

#=============================================================================
#2.truncate :deletes the table data but still the table structure remains

mysql> truncate table emp3;
Query OK, 0 rows affected (0.11 sec)

mysql> select * from emp3;
Empty set (0.01 sec)
#==============================================================================
#drop :drops the entire table from the database
# i,e deletes the entire table data and also the table structure
mysql> drop table emp6;
Query OK, 0 rows affected (0.05 sec)

mysql> select * from emp6;
ERROR 1146 (42S02): Table 'mydb77.emp6' doesn't exist
#============================================================================
#between clause:
#I want those emps whose salaries are between 25000 ans 45000
mysql> select * from emp where sal between 25000 and 45000;
+------+-------+-------+------+------+
| eid  | ename | sal   | sex  | dno  |
+------+-------+-------+------+------+
|  103 | Sony  | 30000 | f    |   11 |
|  104 | Priya | 44000 | f    |   12 |
+------+-------+-------+------+------+

#ex:2 not between
mysql> select * from emp where sal not between 25000 and 45000;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
+------+--------+-------+------+------+

#ex:3 between and not in
#I want those employees whose sal b/w  25000 and 45000 and should not
#belong to dno 11 and 13.

mysql> select * from emp where sal between 25000 and 45000 and dno not in(11,13);
+------+-------+-------+------+------+
| eid  | ename | sal   | sex  | dno  |
+------+-------+-------+------+------+
|  104 | Priya | 44000 | f    |   12 |
+------+-------+-------+------+------+

#===============================================================================
#having clause:
#having clause with group by

#Task : I want the total revenue for each department and the revenue should
#       be more then 25000
#I want the departments whose totrevenue is above 25000

mysql> select dno,sum(sal) from emp group by dno having sum(sal)>25000;
+------+----------+
| dno  | sum(sal) |
+------+----------+
|   11 |    40000 |
|   12 |    66000 |
+------+----------+

#============================================================================
#order by
#i)order by enames
mysql> select * from emp order by ename;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  102 | Blake  | 22000 | m    |   12 |
|  101 | Miller | 10000 | m    |   11 |
|  104 | Priya  | 44000 | f    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
+------+--------+-------+------+------+

#ii)order by sal in descending order

mysql> select * from emp order by sal desc;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  104 | Priya  | 44000 | f    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  101 | Miller | 10000 | m    |   11 |
+------+--------+-------+------+------+

#=============================================================================
#limit:
mysql> select * from emp limit 2;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
+------+--------+-------+------+------+

#==============================================================================

#A Query consisting of
1.group By
2.having
3.order By
4.limit

#ex: I want the top 2 departments with highest revenue(consider only those
#departments whose revenue should be above 30000)

mysql> select dno,sum(sal) as revenue from emp group by dno having
revenue>30000 order by revenue desc limit 2;
+------+---------+
| dno  | revenue |
+------+---------+
|   12 |   66000 |
|   11 |   40000 |
+------+---------+
#==============================================================================
#comments:
#1.single line comment(--)
#2.multi line comment(/*........*/)

#ex: mysql> -- top 2 departments with highest revenue

#ex:
mysql> /* top 2 departments with
   /*> highest revenue */
#==============================================================================
#merging :2 Types

#1.Vertical merging :merging of rows vertically
 ex:union
    union all
 ex: emp1 table---->5rows
     emp2 table---->5ows
      after performing vertical merging--->we get 10rows vertically
 #merging condition :Schema of merging tables should be same

#2.Horizontal merging :merging of columns horizontally
   ex: joins
   ex: table1---->5columns
       table2---->3columns
       after horizontal merging we get 5+3=8columns
   #merging condition :atleast one column should be common in both the tables

 #Types of joins :3types---->1.inner join
                             2.outer join-->3types-->1)left outer join
                                                     2)right outer join
                                                     3)full outer join

1)inner join :only matching records

A=1 B=1
  2   2
  3   3
  4   7
  5   8
  6   9

o/p: matchings
  (1,1)
  (2,2)
  (3,3)

#2.left outer join :matchings+ unmatched records from leftside
#                               i.e total presence of leftside

  (1,1)
  (2,2)
  (3,3)
  (4, )
  (5, )
  (6, )
#3.right outer join :matchings+ unmatched records from rightside
#                               i.e total presence of rightside

  (1,1)
  (2,2)
  (3,3)
  ( ,7)
  ( ,8)
  ( ,9)

#4.full outer join :matchings + unmatched records from leftside
#                               i.e total presence of left side
#                              + unmatched records from rightside
#                               i.e total presence of rightside                            

  (1,1)
  (2,2)
  (3,3)
  (4, )
  (5, )
  (6, )
  ( ,7)
  ( ,8)
  ( ,9)

mysql> insert into emp values(105,'John',50000,'m',13),(106,'Amar',60000,'m',14),(107,'Ajith',70000,'m',15);


mysql> select * from emp;
+------+--------+-------+------+------+
| eid  | ename  | sal   | sex  | dno  |
+------+--------+-------+------+------+
|  101 | Miller | 10000 | m    |   11 |
|  102 | Blake  | 22000 | m    |   12 |
|  103 | Sony   | 30000 | f    |   11 |
|  104 | Priya  | 44000 | f    |   12 |
|  105 | John   | 50000 | m    |   13 |
|  106 | Amar   | 60000 | m    |   14 |
|  107 | Ajith  | 70000 | m    |   15 |
+------+--------+-------+------+------+

mysql> create table dept(dno int,dname varchar(20),city varchar(20));
Query OK, 0 rows affected (0.15 sec)

mysql> insert into dept values(11,'mrkt','hyd');
Query OK, 1 row affected (0.02 sec)

mysql> insert into dept values(12,'HR','pune');
Query OK, 1 row affected (0.01 sec)

mysql> insert into dept values(13,'Sales','pune');
Query OK, 1 row affected (0.01 sec)

mysql> insert into dept values(16,'Accounts','hyd');
Query OK, 1 row affected (0.01 sec)

mysql> insert into dept values(17,'Admin','hyd');
Query OK, 1 row affected (0.01 sec)

mysql> select * from dept;
+------+----------+------+
| dno  | dname    | city |
+------+----------+------+
|   11 | mrkt     | hyd  |
|   12 | HR       | pune |
|   13 | Sales    | pune |
|   16 | Accounts | hyd  |
|   17 | Admin    | hyd  |
+------+----------+------+
5 rows in set (0.00 sec)

#1.inner join:

mysql> select eid,ename,sal,sex,e.dno,dname,city from emp e join dept d on (e.dno=d.dno);
+------+--------+-------+------+------+-------+------+
| eid  | ename  | sal   | sex  | dno  | dname | city |
+------+--------+-------+------+------+-------+------+
|  101 | Miller | 10000 | m    |   11 | mrkt  | hyd  |
|  102 | Blake  | 22000 | m    |   12 | HR    | pune |
|  103 | Sony   | 30000 | f    |   11 | mrkt  | hyd  |
|  104 | Priya  | 44000 | f    |   12 | HR    | pune |
|  105 | John   | 50000 | m    |   13 | Sales | pune |
+------+--------+-------+------+------+-------+------+
5 rows in set (0.00 sec)

#2.left outer join:
mysql> select eid,ename,sal,sex,e.dno,dname,city from emp e left outer join dept d on (e.dno=d.dno);
+------+--------+-------+------+------+-------+------+
| eid  | ename  | sal   | sex  | dno  | dname | city |
+------+--------+-------+------+------+-------+------+
|  101 | Miller | 10000 | m    |   11 | mrkt  | hyd  |
|  102 | Blake  | 22000 | m    |   12 | HR    | pune |
|  103 | Sony   | 30000 | f    |   11 | mrkt  | hyd  |
|  104 | Priya  | 44000 | f    |   12 | HR    | pune |
|  105 | John   | 50000 | m    |   13 | Sales | pune |
|  106 | Amar   | 60000 | m    |   14 | NULL  | NULL |
|  107 | Ajith  | 70000 | m    |   15 | NULL  | NULL |
+------+--------+-------+------+------+-------+------+

#right outer join:
mysql> select eid,ename,sal,sex,e.dno,dname,city from emp e right outer join dept d on (e.dno=d.dno);
+------+--------+-------+------+------+----------+------+
| eid  | ename  | sal   | sex  | dno  | dname    | city |
+------+--------+-------+------+------+----------+------+
|  103 | Sony   | 30000 | f    |   11 | mrkt     | hyd  |
|  101 | Miller | 10000 | m    |   11 | mrkt     | hyd  |
|  104 | Priya  | 44000 | f    |   12 | HR       | pune |
|  102 | Blake  | 22000 | m    |   12 | HR       | pune |
|  105 | John   | 50000 | m    |   13 | Sales    | pune |
| NULL | NULL   |  NULL | NULL | NULL | Accounts | hyd  |
| NULL | NULL   |  NULL | NULL | NULL | Admin    | hyd  |
+------+--------+-------+------+------+----------+------+








       














   













   











































































































































































































     




































































































































































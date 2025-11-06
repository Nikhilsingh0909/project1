#Mysql Connectivity with python

import mysql.connector


#connect to mysql

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="pythonDB1"

)


#create a cursor for run sql commands 

cursor=conn.cursor()

#insert data

sql="insert into user(name,email,age) values(%s,%s,%s)"

name = input("Enter Name")
email=input("Enter Email")
age = int(input("Enter Age"))

#Validatd name , email and age

data=(name,email,age)
cursor.execute(sql,data)   #executes the sql query with yoour data



conn.commit()    #save changes

print("Data insert successfully")

#fetch all users
cursor.execute("select*from user")
rows =cursor.fetchall()
for row in rows:
    print(row)


#close cursor and connection

cursor.close()
conn.close()
print("Connection closed successfully")

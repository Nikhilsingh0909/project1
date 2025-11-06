import mysql.connector  #import the library

#Establish connection

conn=mysql.connector.connect(

    host="localhost",  #usually localhost
    user="root",       #your mysql username
    password="root",   #mysql password
    database="pythonDB"   #database name

)

#create a cursor object (used to run sql queries)

cursor=conn.cursor()

print("Database connected successfully")


#Insert Data

sql="INSERT INTO users(name,email,age) VALUES (%S,%S,%S)"
data=("Nikhil","nikhil@gmail.com",22)
cursor.execute(sql,data)
conn.commit()  #save changes to database

print("Data insert successfully! ")


#close connection

cursor.close()
conn.close()


print("Connection closed succeessfully")
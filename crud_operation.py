#(1) Import & Connect to Mysql
import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="hospital"
)

cursor=conn.cursor()
print("Databse connected successfully!")

#(2) CREATE(Insert Data)
#Add a new record in the table

username=input("Enter username: ")
email=input("Enter your email: ")
password=input("Enter your password: ")
age=input("Enter your age: ")

sql="INSERT INTO user(username,email,password,age) VALUES(%s,%s,%s)"
cursor.execute(sql,(username,email,password,age))
conn.commit()
print("Record inserted successfully!")

#(3) READ(Fetch data)
#view all records from the table

cursor.execute("SELECT* FROM user")
records=cursor.fetchall()
print("\n All users:")
for row in records:
    print (row)


#(4)UPDATE(Modify data)
#change existing records in the table.
user_id=input("\n Enter usuer ID to update: ")
new_email=input("Enter new email: ")

sql="UPDATE user SET email = %s  WHERE id=%s"
cursor.execute(sql,(new_email, user_id))
conn.commit()
print("Recors updated successfully!")

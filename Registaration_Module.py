# import libraries
import mysql.connector
import re     #for email validation

#(1)connect to database

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="hospital"
)

cursor=conn.cursor()
print("Connected to database")

#(2)get user input

username=input("Enter user name")
email=input("Enter user email")
password=input("Enter user password")
age=input("Enter user age")


#(3)Validation
#(a)required fields

if not username or not email or not password or not age:
    print("All fields required!")
    conn.close()
    exit()

#(b) Username Should Be letters or numbers
if not username.isalnum():
    print("Username must conatin only letters and numbers!")
    conn.close()
    exit()


#(c) Email validation using regex
email_pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
if not re.match(email_pattern,email):
    print("Enter a valid email")
    conn.close()
    exit()
    

#(d)Age must be a positive numbers
if not age.isdigit()or int(age) <1:
    print("Age must be a positive number!")
    conn.close()
    exit()

#(e) Password length check

if len(password)<6:
    print("Password must be at least 6 characters!")
    conn.close()
    exit()


#(f) Check if username already exits

cursor.execute("SELECT * FROM users WHERE username = %s",(username,)) 
if cursor.fetchone():
    print("username already exists! try another one.")
    conn.close()
    exit()

#(4) Insert Data into Database

sql="INSERT INTO users(username,email,password,age) VALUES(%s,%s,%s,%s)"
cursor.execute(sql,(username,email,password,age))
conn.commit()
print("Registration successfully!")


#(5) Close cursor and connection

cursor.close()
conn.close()
print("Connection closed successfully!")
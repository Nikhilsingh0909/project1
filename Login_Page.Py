import mysql.connector

#(1) Connect to mYsql Database
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="hospital"
)
cursor=conn.cursor()
print("DataBase Connected Successfully")

#(2) Get input from users
username=input("Enter your name: ").strip()
password=input("Enter your password:").strip()

#(3)Validation-check empty fields

if not username or not password:
    print("Bonth fields are required!")
    conn.close()
    exit()

#(4) Check if username already exists and password is correct
query="SELECT * FROM users WHERE username = %s AND password=%s"
cursor.execute(query,(username,password))
user=cursor.fetchone()


#(5) Decision
if user:
    print(f"Login Successful! Welcome, {username}.")
else:
    print("Invalid username and password!")


#(6) Close connection
cursor.close()
conn.close()
print("Connection closed.")


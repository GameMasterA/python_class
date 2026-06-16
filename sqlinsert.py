import sqlite3 

name=str(input("Enter Your Name: "))
age=int(input("Enter Your age: "))

conn=sqlite3.connect('example.db')
cursor=conn.cursor()

cursor.execute('''INSERT INTO users (name, age) VALUES (?, ?)''', (name, age))

conn.commit()
conn.close()

print("Data inserted successfully.")
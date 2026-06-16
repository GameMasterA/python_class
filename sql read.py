import sqlite3 
conn=sqlite3.connect('example.db')
cursor=conn.cursor()

cursor.execute('''SELECT * FROM users''')

records=cursor.fetchall()
for i in records:
    print(i)

conn.commit()
conn.close()

print("Data retrieved successfully.")
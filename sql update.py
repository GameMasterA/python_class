conn=sqlite3.connect('example.db')
cursor=conn.cursor()

cursor.execute('''UPDATE users
               SET name=?, age=?
               WHERE id=?
               ''', ('Alice', 30, 2))

conn.commit()
conn.close()

print("Database and table updated successfully.")
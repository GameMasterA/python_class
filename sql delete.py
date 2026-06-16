conn=sqlite3.connect('example.db')
cursor=conn.cursor()

cursor.execute('''DELETE FROM users
               WHERE id=?
               ''', (2))

conn.commit()
conn.close()

print("Data deleted
      successfully.")
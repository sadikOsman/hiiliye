import sqlite3

conn = sqlite3.connect('demo.db')
c = conn.cursor()
c.execute('DROP TABLE IF EXISTS users')
c.execute('''
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL
    )
''')
c.execute("INSERT INTO users (username, password) VALUES ('Admin', 'Admin@123')")
conn.commit()
conn.close()
print("Database initialized with Admin user.")
import sqlite3

# Tạo tệp cơ sở dữ liệu
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Tạo bảng users
cursor.execute('''
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
''')

# Thêm dữ liệu mẫu
cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'admin123')")
cursor.execute("INSERT INTO users (username, password) VALUES ('user', 'user123')")

conn.commit()
conn.close()

print("Database and table created successfully.")

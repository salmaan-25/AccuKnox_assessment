import csv
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Start with a clean table on each run
cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE
    )
""")

with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (row["name"].strip(), row["email"].strip()),
        )

conn.commit()

# Read and display stored users
cursor.execute("SELECT id, name, email FROM users")
for user_id, name, email in cursor.fetchall():
    print(f"{user_id} | {name} | {email}")

conn.close()

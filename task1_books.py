import sqlite3
import requests

#Api request and data retrieval with params.
API_URL = "https://openlibrary.org/search.json?q=python programming&limit=10"

response = requests.get(API_URL, timeout=15)
if response.status_code != 200:
    print("Failed to fetch books:", response.status_code)
    raise SystemExit(1)

books = response.json().get("docs", [])


#Db connection and operations.
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        publication_year INTEGER
    )
""")

# Keep the table fresh on each run.
cursor.execute("DELETE FROM books")

for book in books:
    title = book.get("title", "Unknown")
    authors = book.get("author_name", ["Unknown"])
    author = authors[0]
    year = book.get("first_publish_year")

    cursor.execute(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, author, year),
    )

conn.commit()

# Read and display stored books
cursor.execute("SELECT title, author, publication_year FROM books")
print("\nTitle | Author | Publication Year\n")
for title, author, year in cursor.fetchall():
    print(f"{title} | {author} | {year}")

conn.close()

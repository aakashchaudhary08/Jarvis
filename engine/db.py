import csv
import sqlite3

conn = sqlite3.connect("jarvis.db")
cursor = conn.cursor()

# Create system command table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sys_command(
    id INTEGER PRIMARY KEY,
    name TEXT,
    path TEXT
)
""")

# Create web command table
cursor.execute("""
CREATE TABLE IF NOT EXISTS web_command(
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE,
    url TEXT
)
""")

# Insert data safely (no duplicates)
cursor.execute("INSERT OR IGNORE INTO web_command (name, url) VALUES (?, ?)", ("youtube", "https://www.youtube.com/"))
cursor.execute("INSERT OR IGNORE INTO web_command (name, url) VALUES (?, ?)", ("canva", "https://www.canva.com/"))

# Remove duplicate entries (extra safety)
cursor.execute("""
DELETE FROM web_command
WHERE id NOT IN (
    SELECT MIN(id)
    FROM web_command
    GROUP BY name
)
""")

# Create contacts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    mobile_no TEXT UNIQUE,
    email TEXT
)
""")

# 🧠 CHANGE THIS AFTER CHECKING CSV
desired_columns_indices = [0, 1]

with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
    csvreader = csv.reader(csvfile)

    next(csvreader, None)  # skip header

    for row in csvreader:
        if len(row) > max(desired_columns_indices):
            name = row[desired_columns_indices[0]].strip()
            mobile = row[desired_columns_indices[1]].strip()

            # ❗ SKIP EMPTY NUMBERS
            if mobile:
                cursor.execute(
                    "INSERT OR IGNORE INTO contacts (name, mobile_no) VALUES (?, ?)",
                    (name, mobile)
                )

# ✅ DELETE DUPLICATES (MUST)
cursor.execute("""
DELETE FROM contacts
WHERE id NOT IN (
    SELECT MIN(id)
    FROM contacts
    GROUP BY name, mobile_no
)
""")

conn.commit()
conn.close()

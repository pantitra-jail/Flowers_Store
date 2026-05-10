import sqlite3

# Connect to SQLite database (creates the file if it doesn't exist)
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table
cursor.execute('''
CREATE TABLE Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
''')

# Create Flowers table with Foreign Key
cursor.execute('''
CREATE TABLE Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL,
    description TEXT,
    category_id INTEGER,
    FOREIGN KEY (category_id) REFERENCES Categories(id)
)
''')

# Insert mock data into Categories (4 categories)
categories = [
    ('Roses',),
    ('Tulips',),
    ('Lilies',),
    ('Orchids',)
]
cursor.executemany('INSERT INTO Categories (name) VALUES (?)', categories)

# Insert mock data into Flowers (5 flowers)
flowers = [
    ('Red Rose', 10.99, 'A beautiful red rose', 1),
    ('White Tulip', 8.50, 'Elegant white tulip', 2),
    ('Pink Lily', 12.00, 'Fragrant pink lily', 3),
    ('Purple Orchid', 15.75, 'Exotic purple orchid', 4),
    ('Yellow Rose', 11.25, 'Bright yellow rose', 1)
]
cursor.executemany('INSERT INTO Flowers (name, price, description, category_id) VALUES (?, ?, ?, ?)', flowers)

# Commit changes and close connection
conn.commit()
conn.close()

print("Database 'flowers_store.db' created successfully with tables and mock data!")
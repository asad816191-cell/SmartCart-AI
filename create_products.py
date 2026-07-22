import sqlite3

conn = sqlite3.connect("smartcart.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    image TEXT NOT NULL
)
""")

products = [
    ("Gaming Laptop", 250000, "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600"),
    ("Wireless Headphones", 12000, "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600"),
    ("Smart Watch", 18000, "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600")
]

cursor.executemany(
    "INSERT INTO products(name, price, image) VALUES(?,?,?)",
    products
)

conn.commit()
conn.close()

print("✅ Products table created successfully!")
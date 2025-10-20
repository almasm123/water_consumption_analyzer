import sqlite3

def init_db():
    conn = sqlite3.connect("water.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS usage(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            usage_liters REAL,
            category TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_usage(date, usage_liters, category):
    conn = sqlite3.connect("water.db")
    c = conn.cursor()
    c.execute("INSERT INTO usage(date, usage_liters, category) VALUES (?, ?, ?)", 
              (date, usage_liters, category))
    conn.commit()
    conn.close()

def fetch_all():
    conn = sqlite3.connect("water.db")
    c = conn.cursor()
    c.execute("SELECT * FROM usage")
    rows = c.fetchall()
    conn.close()
    return rows

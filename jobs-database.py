import sqlite3

conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()

# Enable foreign key enforcement
cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY,
    job TEXT,
    start_date TEXT,
    completed_date TEXT,
    approved_date TEXT,
    location TEXT,
    site_agent_id INTEGER,
    crew_id INTEGER,
    FOREIGN KEY (site_agent_id) REFERENCES site_agent(id),
    FOREIGN KEY (crew_id) REFERENCES crew(id)
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS site_agent (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS crew (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
""")

conn.commit()
conn.close()

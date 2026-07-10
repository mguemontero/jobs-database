import sqlite3

conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()

# Enable FK enforcement
cursor.execute("PRAGMA foreign_keys = ON;")


cursor.execute("INSERT INTO site_agent (name) VALUES (?)", ("John Murphy",))
cursor.execute("INSERT INTO crew (name) VALUES (?)", ("Crew A",))

cursor.execute("""
INSERT INTO jobs (job, start_date, location, site_agent_id, crew_id)
VALUES (?, ?, ?, ?, ?)
""", ("Road Repair", "2026-05-14", "Dublin", 1, 1))

conn.commit()
conn.close()

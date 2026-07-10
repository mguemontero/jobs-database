import sqlite3

conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

sample_jobs = [
    ("Pothole Repairs", "2026-05-16", "Cork", 1, 1),
    ("Footpath Upgrade", "2026-05-18", "Galway", 1, 1),
    ("Drainage Maintenance", "2026-05-20", "Limerick", 1, 1),
    ("Bridge Inspection", "2026-05-22", "Waterford", 1, 1),
    ("Street Lighting Repair", "2026-05-25", "Kilkenny", 1, 1),
    ("Road Marking Refresh", "2026-05-28", "Sligo", 1, 1),
    ("Traffic Signal Upgrade", "2026-06-01", "Dundalk", 1, 1),
    ("Cycle Lane Installation", "2026-06-03", "Dublin", 1, 1)
]

cursor.executemany("""
INSERT INTO jobs (job, start_date, location, site_agent_id, crew_id)
VALUES (?, ?, ?, ?, ?)
""", sample_jobs)

conn.commit()
conn.close()

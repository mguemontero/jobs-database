import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

job_names = [
    "Pothole Repairs", "Road Resurfacing", "Footpath Upgrade", "Drainage Maintenance",
    "Bridge Inspection", "Street Lighting Repair", "Road Marking Refresh",
    "Traffic Signal Upgrade", "Cycle Lane Installation", "Tree Trimming",
    "Signage Replacement", "Flood Barrier Check", "Utility Duct Survey",
    "Kerb Replacement", "Manhole Cover Repair", "Crash Barrier Repair",
    "Roundabout Maintenance", "Pedestrian Crossing Upgrade", "Gully Cleaning",
    "Winter Gritting Prep"
]

locations = [
    "Dublin", "Cork", "Galway", "Limerick", "Waterford", "Kilkenny", "Sligo",
    "Dundalk", "Bray", "Navan", "Athlone", "Carlow", "Wexford", "Tralee",
    "Ennis", "Letterkenny", "Mullingar", "Tullamore", "Naas", "Clonmel"
]

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

start_range = datetime(2026, 1, 1)
end_range = datetime(2026, 12, 31)

jobs_to_insert = []

for _ in range(100):
    job = random.choice(job_names)
    location = random.choice(locations)
    start_date = random_date(start_range, end_range).strftime("%Y-%m-%d")
    site_agent_id = 1
    crew_id = 1

    jobs_to_insert.append((job, start_date, location, site_agent_id, crew_id))

cursor.executemany("""
INSERT INTO jobs (job, start_date, location, site_agent_id, crew_id)
VALUES (?, ?, ?, ?, ?)
""", jobs_to_insert)

conn.commit()
conn.close()

print("Inserted 100 randomised jobs.")

import sqlite3

conn = sqlite3.connect("mydatabase.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")


cursor.execute("""
SELECT 
    jobs.id,
    jobs.job,
    jobs.start_date,
    site_agent.name AS agent,
    crew.name AS crew
FROM jobs
JOIN site_agent ON jobs.site_agent_id = site_agent.id
JOIN crew ON jobs.crew_id = crew.id;
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()

from fastapi import FastAPI, HTTPException
import sqlite3
from pydantic import BaseModel

app = FastAPI(title="Jobs API")

DATABASE = "mydatabase.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

class Job(BaseModel):
    job: str
    start_date: str
    location: str
    site_agent_id: int
    crew_id: int

@app.get("/jobs")
def list_jobs():
    conn = get_db()
    rows = conn.execute("""
        SELECT jobs.id, jobs.job, jobs.start_date, jobs.location,
               site_agent.name AS agent, crew.name AS crew
        FROM jobs
        JOIN site_agent ON jobs.site_agent_id = site_agent.id
        JOIN crew ON jobs.crew_id = crew.id
    """).fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.get("/jobs/{job_id}")
def get_job(job_id: int):
    conn = get_db()
    row = conn.execute("""
        SELECT jobs.id, jobs.job, jobs.start_date, jobs.location,
               site_agent.name AS agent, crew.name AS crew
        FROM jobs
        JOIN site_agent ON jobs.site_agent_id = site_agent.id
        JOIN crew ON jobs.crew_id = crew.id
        WHERE jobs.id = ?
    """, (job_id,)).fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return dict(row)

@app.post("/jobs")
def create_job(job: Job):
    conn = get_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO jobs (job, start_date, location, site_agent_id, crew_id)
            VALUES (?, ?, ?, ?, ?)
        """, (job.job, job.start_date, job.location, job.site_agent_id, job.crew_id))
        conn.commit()
        new_id = cursor.lastrowid
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Invalid foreign key")
    finally:
        conn.close()

    return {"id": new_id, "message": "Job created"}

@app.put("/jobs/{job_id}")
def update_job(job_id: int, job: Job):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM jobs WHERE id = ?", (job_id,))
    if cursor.fetchone() is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Job not found")

    cursor.execute("""
        UPDATE jobs
        SET job = ?, start_date = ?, location = ?, site_agent_id = ?, crew_id = ?
        WHERE id = ?
    """, (job.job, job.start_date, job.location, job.site_agent_id, job.crew_id, job_id))

    conn.commit()
    conn.close()

    return {"message": "Job updated"}

@app.delete("/jobs/{job_id}")
def delete_job(job_id: int):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
    conn.commit()
    conn.close()

    return {"message": "Job deleted"}

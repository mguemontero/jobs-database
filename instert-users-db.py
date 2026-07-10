import csv
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="mydb"
)

cursor = conn.cursor()

with open("users.csv", "r") as f:
    reader = csv.reader(f)
    next(reader)  # skip header

    for row in reader:
        cursor.execute(
            "INSERT INTO users (id, name, email) VALUES (%s, %s, %s)",
            row
        )

conn.commit()
cursor.close()
conn.close()

print("Import complete!")
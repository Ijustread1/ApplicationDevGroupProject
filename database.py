import sqlite3
db_connection = sqlite3.connect("cybersecurity_incidents.db")
db_cursor = db_connection.cursor()
db_cursor.execute("""
    CREATE TABLE IF NOT EXISTS cybersecurity_incidents (
        incident_id INTEGER PRIMARY KEY,
        incident_type TEXT NOT NULL,
        severity TEXT NOT NULL,
        status TEXT NOT NULL
    )
""")
INSERT INTO cybersecurity_incidents
    (incident_id, incident_type, severity, status)
VALUES (?,?,?,?);
db_connection.close()
print("The incident tracker database and table are ready")


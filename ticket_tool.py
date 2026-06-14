import sqlite3

def create_ticket(issue):

    conn = sqlite3.connect("tickets.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tickets(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        issue TEXT
    )
    """)

    cursor.execute(
        "INSERT INTO tickets(issue) VALUES(?)",
        (issue,)
    )

    conn.commit()

    ticket_id = cursor.lastrowid

    conn.close()

    return f"Ticket Created Successfully! Ticket ID: {ticket_id}"
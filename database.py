'''creating a database connection and a cursor to execute SQL queries. The connection is established using the sqlite3 library, and the cursor is used to interact with the database. The connection is set to autocommit mode, meaning that changes made to the database are automatically saved without needing to call commit() explicitly.'''
import sqlite3

conn = sqlite3.connect("members.db")
cursor = conn.cursor()

DB_NAME = "members.db"

def create_table():
    #Create the members table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS members (
            member_id TEXT PRIMARY KEY,
            name TEXT,
            plan TEXT,
            join_date DATE,
            visits INTEGER,
            fee REAL,
            end_date DATE,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()

def import_members_to_db(members):
    #Import members into the database
    cursor.execute("DELETE FROM members")  # Clear existing data
    for member in members:
        cursor.execute('''
            INSERT INTO members (member_id, name, plan, join_date, visits, fee, end_date, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            member["member_id"],
            member["name"],
            member["plan"],
            member["join_date"].strftime("%Y-%m-%d"),
            member["visits"],
            member.get("fee", 0.0),
            member.get("end_date", "").strftime("%Y-%m-%d") if member.get("end_date") else None,
            member.get("status", "")
        ))
    conn.commit()
    conn.close()

def add_member_to_db(member):
    #Add a single member to the database
    cursor.execute('''
        INSERT INTO members (member_id, name, plan, join_date, visits, fee, end_date, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        member["member_id"],
        member["name"],
        member["plan"],
        member["join_date"].strftime("%Y-%m-%d"),
        member["visits"],
        member.get("fee", 0.0),
        member.get("end_date", "").strftime("%Y-%m-%d") if member.get("end_date") else None,
        member.get("status", "")
    ))
    conn.commit()
    conn.close()

def find_member_in_db(member_id):
    #Find a member in the database by member_id
    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members WHERE member_id = ?", (member_id,))
        result = cursor.fetchone()
    finally:
        conn.close()
    return result

def get_all_members_from_db():
    #Get all members from the database
    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members ORDER BY member_id")
        results = cursor.fetchall()
    finally:
        conn.close()
    return results

def update_visits_in_db(member_id, visits):
    #Update the visits for a member in the database
    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE members SET visits = ? WHERE member_id = ?", (visits, member_id))
        conn.commit()
    finally:
        conn.close()

def delete_member_from_db(member_id):
    #Delete a member from the database by member_id
    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM members WHERE member_id = ?", (member_id,))
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()

def rollback_demo():
    #insert the same ID twice in ONE transaction, return True if the rollback was successful
    conn = sqlite3.connect(DB_NAME)
    rolled_back = False
    try:
        sql = "INSERT  INTO members VAUES('TEST', 'Temp', 'Basic',\ '2024-01-01', 0, 0.0, '2024-02-01', 'Active')"
        conn.execute(sql)
        conn.execute(sql)  # same ID again -> Error
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
        count = conn.execute("SELECT COUNT(*) FROM members WHERE member_id = 'TEST'").fetchone()[0]
        rolled_back = (count == 0)
    finally:
        conn.close()
    return rolled_back

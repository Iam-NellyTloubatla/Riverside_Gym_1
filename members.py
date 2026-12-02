import csv
from datetime import datetime, timedelta

'''def read_members_from_csv(file_path):
    #clean stray spaces treating row as a set of named fields
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        members = []
        for row in reader:
            member = {key.strip(): value.strip() for key, value in row.items()}
            members.append(member)
    return members

def filter_members_by_date(members_id, start_date, end_date):
    filtered_members = []
    for member in members_id:
        join_date_str = member.get('join_date')
        if join_date_str:
            try:
                join_date = datetime.strptime(join_date_str, '%Y-%m-%d')
                if start_date <= join_date <= end_date:
                    filtered_members.append(member)
            except ValueError:
                # Handle invalid date format
                continue
    return filtered_members'''

'''cleaning and validating the data from the CSV file, checking for valid plans, join dates, and visits. It also includes functions to calculate fees, membership status, and other member-related information.'''
PLANS = ("Basic", "Standard", "Premium")
MEMBERSHIP_DAYS = 30

def clean_row(row):
    #check one CSV row. Remeber (member, None) or (None, reason)
    member_id = row["member_id"].strip()
    name = row["name"].strip()
    plan = row["plan"].strip()

    if plan not in PLANS:
        return None, "unknown plan"

    try:
        date_text = row["join_date"].strip()
        join_date = datetime.strptime(date_text, "%Y-%m-%d").date()
    except ValueError:
        return None, "invalid join date"

    try:
        visits = int(row["visits"].strip())
    except ValueError:
        return None, "Visit is not a whole number"
    if visits < 0:
        return None, "Visit is negative"

    member = {
        "member_id": member_id,
        "name": name,
        "plan": plan,
        "join_date": join_date,
        "visits": visits
    }
    return member, None

def read_members_from_csv(file_path):
    #Read CSV file. Returns the accepted and rejected rows.
    members = []
    rejected_rows = []
    line_number =2 #line 1 is the header
    try:
        file=open(file_path, mode='r', newline='', encoding='utf-8')
        for row in csv.DictReader(file):
            member, reason = clean_row(row)
            if member is None:
                rejected_rows.append((line_number, reason))
            else:
                members.append(member)
            line_number += 1
        file.close()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
    return members, rejected_rows

from array import array 
'''calculating numbe of active members, total visits, and other statistics. It also includes functions to sort members by visits, find members by ID, and calculate fees based on plans and visits.'''
OPENING_HOURS =(5,21) # a second tuple: opening and closing hours

def get_plans_in_use(members):
    #Return a set of plans in use by members
    plans_in_use = set()
    for member in members:
        plan = member.get("plan")
        if plan in PLANS:
            plans_in_use.add(plan)
    return plans_in_use

def get_visits_array(members):
    #Return an array with the total visits per plan
    visits_array = array('i', [0] * len(PLANS))
    for member in members:
        plan = member.get("plan")
        visits = member.get("visits", 0)
        if plan in PLANS:
            visits_array[PLANS.index(plan)] += visits
    return visits_array

def get_visits(members, plan):
    #Return the total visits for a specific plan
    total_visits = 0
    for member in members:
        if member.get("plan") == plan:
            total_visits += member.get("visits", 0)
    return total_visits

def sort_by_visits(members):
    #Return a list of members sorted by visits in descending order
    return sorted(members, key=lambda x: x.get("visits", 0), reverse=True)

def find_member_by_id(members, member_id):
    #Return the member with the specified member_id
    for member in members:
        if member.get("member_id") == member_id:
            return member
    return None

def get_base_price(plan):
    #Return the base price for a specific plan
    if plan == "Basic":
        return 200.0
    elif plan == "Standard":
        return 350.0
    elif plan == "Premium":
        return 500.0
    else:
        return 0.0
    return get_base_price

def get_discounted(visits):
    #Return the discounted price based on the number of visits
    if visits >= 15:
        discount = 0.10
    elif visits >= 20:
        discount = 0.05
    else:
        discount = 0.0
    return discount

def calculate_fee(plan, visits):
    price = get_base_price(plan)
    discount = get_discounted(visits)
    return round(price - (price * discount), 2)

def add_fee_to_members(members):
    #Add the fee to each member based on their plan and visits
    for member in members:
        plan = member.get("plan")
        visits = member.get("visits", 0)
        fee = calculate_fee(plan, visits)
        member["fee"] = fee

from datetime import datetime, timedelta
'''def calculate_end_date(join_date):
    #Calculate the end date of membership based on join date and membership duration'''
CHECK_DATE = datetime(2026, 3, 25)  # Example check date

def calculate_end_date(join_date):
    #Calculate the end date of membership based on join date and membership duration
    return join_date + timedelta(days=MEMBERSHIP_DAYS)

def get_status(rnd_date, check_date):
    #Return the status of a member based on their join date and the check date
    if rnd_date > check_date:
        return "Not yet joined"
    elif rnd_date + timedelta(days=MEMBERSHIP_DAYS) < check_date:
        return "Membership expired"
    else:
        return "Active"

def add_end_date_and_status(members, check_date):
    #Add the end date and status to each member based on their join date and the check date
    for member in members:
        join_date = member.get("join_date")
        if join_date:
            end_date = calculate_end_date(join_date)
            status = get_status(join_date, check_date)
            member["end_date"] = end_date
            member["status"] = status

class Member:
    ''''A class representing a gym member and their data. It includes methods to calculate fees, membership status, and other member-related information.'''
    Member = ("member_id", "plan", "join_date", "visits", "fee", "end_date", "status")
    def __init__(self, member_id, plan, join_date, visits):
        self.member_id = member_id;
        self.plan = plan;
        self.join_date = join_date;
        self.visits = visits;
        self.fee = calculate_fee(plan, visits);
        self.end_date = calculate_end_date(join_date);
        self.status = get_status(join_date, CHECK_DATE);

    def visits(self):
        return self.visits

    def visits(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Visits must be a non-negative integer.")
        self.visits = value

    def base_price(self):
        return 200.00

    def monthly_fee(self):
        price=self.base_price()
        discount = get_discounted(self.visits)
        return round(price - (price * discount), 2)

    class standard(Member):
        standard = ("plan", "fee", "end_date", "status", "start_date")
        def base_price(self):
            return 350.00

    class premium(Member):
        premium = ("plan", "fee", "end_date", "status", "start_date")
        def base_price(self):
            return 500.00

    def build_member_objects(members):
        #Create the right kind of object for each member dictionary
        object =[]
        for member in members:
            plan = member.get("plan")
            if plan == "Basic":
                obj = Member(member["member_id"], member["plan"], member["join_date"], member["visits"])
            elif plan == "Standard":
                obj = Member.standard(member["member_id"], member["plan"], member["join_date"], member["visits"])
            elif plan == "Premium":
                obj = Member.premium(member["member_id"], member["plan"], member["join_date"], member["visits"])
            else:
                continue  # Skip unknown plans
            object.append(obj)
        return object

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


'''Writting a report to a CSV file. The function takes a list of members and a file path as input, and writes the member data to the specified CSV file. It includes error handling for file writing issues.'''
import zipfile

def write_report_to_csv(filename, members, rejected, total_fees):
    try:
        file = open(filename, mode='w', newline='', encoding='utf-8')
        file.write("Riverside Gym Members Report\n")
        file.write(f"Valid Members: {len(members)}\n")
        file.write(f"Rejected Rows: {len(rejected)}\n")
        file.write(f"Total Fees: {total_fees:.2f}\n")

        file.write("Members:\n")
        for m in members:
            file.write(f"{m['member_id']},{m['name']},{m['plan']},{m['join_date']},{m['visits']},{m.get('fee', 0.0)},{m.get('end_date', '')},{m.get('status', '')}\n")

        file.write("Rejected Rows:\n")
        for line_number, reason in rejected:
            file.write(f"Line {line_number}: {reason}\n")

        file.write(f"\nTotal Monthly fees: R{total_fees:.2f}\n")
        file.close()
        return True
    except IOError as e:
        print(f"Error writing to file: {e}")
        return False

def check_and_append(filename):
    #Read the report back to confirm it exixts, then add a last line
    try:
        file =open(filename,"r")
        lines = file.readlines()
        file.close()
        file = open(filename, "a")
        file.write("Report checked and confirmed: " + str(len(lines)) + " lines\n")
        file.close()
        return len(lines)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return 0

def make_backup(filename):
    try:
        with zipfile.ZipFile(filename + ".zip", 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(filename)
        return True
    except IOError as e:
        print(f"Error creating backup: {e}")
        return False

#Create a window that will show 7 lines of Members data, will have buttons to scroll up and down, left and right. and will enable the user to add, delete and make changes and also a search button
import tkinter as tk
from tkinter import messagebox

import sqlite3
import csv

root = tk.Tk()
root.title("Riverside Gym Members")

status = tk.StringVar(value="Ready")
plan = tk.StringVar(value="Basic")

tk.Label(root, text="Member ID").grid(row=0, column=0, sticky="w")
entry_id = tk.Entry(root, width=30)
entry_id.grid(row=0, column=1)

tk.Label(root, text="Member ID").grid(row=1, column=0, sticky="w")
entry_name = tk.Entry(root, width=30)
entry_name.grid(row=1, column=1)

tk.Label(root, text="Plan").grid(row=2, column=0, sticky="w")
plan_menu = tk.OptionMenu(root, plan, *logic.PLANS)
plan_menu.grid(row=2, column=1, sticky="w")

tk.Label(root, text="Join date (YYY-MM-DD)").grid(row=3, column=0, sticky="w")
entry_date= tk.Entry(root, width=30)
entry_date.grid(row=3, column=1)

tk.Label(root, text="Visits").grid(row=4, column=0, sticky="w")
entry_visits = tk.Entry(root, width=30)
entry_visits.grid(row=4, column=1)

member_list = tk.Listbox(root, width=90, height=12)
member_list.grid(row=6, column=0, columnspan=2, padx=5,pady=5)

tk.Label(root, textvariable=status, fg="blue").grid(row=7, column=0,columnspan=2)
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



'''Create a window that will show 7 lines of Members data, will have buttons to scroll up and down, left and right. and will enable the user to add, delete and make changes and also a search button'''
import tkinter as tk
from tkinter import messagebox
import csv

logic= "logic.py"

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
plan_menu = tk.OptionMenu(root, plan, logic)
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

DB_NAME= "members.db"
R = "fee"
def refresh():
    member_list.delete(0, tk.END)
    for row in DB_NAME.get_all_members():
        member_id, fullname, m_plan, join_date, visits = row
        jon= datetime.strptime(join_date, "$Y-4m-4D").date()
        end_date = logic.calculate, end_date(join_date)
        fee=logic.calculate_fee(m_plan, visits)
        member_list.insert(tk.END, {f"{member_id}| {fullname} |"
                           f"ends {end_date} | {visits} |"
                           f"{R + fee:.2f}"})
    status.set("List refreshed from the database.")    

def add_clicked():
    row ={"member_id": entry_id.get(), "name": entry_name.get(), "plan": plan.get(), 
          "Join date": entry_date.get(), "visits": entry_visits.get()}
    member, reason = logic.clean 
    if member is None:
        status.set("Cannot add: "+ reason)
    elif DB_NAME.add_member(member):
        refresh()
        status.set("member" + member + ["member_id"] + "added")
    else:
        status.set("The member ID already exist.")

def find_clicked():
    member_id = entry_id.get().strip()
    row = DB_NAME.find_member(member_id)
    if row is None:
        status.set("No member found with ID" + member_id)
    else:
        status.set(f"Found: (row[1]), row[2] plan, row[4] visits")

def update_clicked():
    member_id = entry_id.get().strip()
    try:
        visits =int(entry_visits.get())
    except ValueError:
        status.set("Visist must be a whole number.")
        return
    if visits <0:
        status.set("Visits cannot be negative")
    elif DB_NAME.update_visits(member_id, visits):
        refresh()
        status.set("Visits updated")
    else:
        status.set("No number found wit ID" + member_id)

def delete_clicked():
    member_id = entry_id.get().strip()
    if DB_NAME.delete_member(member_id):
        refresh()
        status.set("member" + member_id + "deleted")
    else:
        status.set("No member found wih ID" + member_id)

def total_click():
    total = 0.0
    rows = DB_NAME.get_all_members()
    for row in rows:
        total = total + logic.calculate_fee(row[2],row[4])
    status.set(f"{len(row)}members. Total_Monthly_fees: R{total:.2f}")

button_row = tk.Frame(root)
button_row.grid(row=5, column=0, columnspan=2, pady=5)
tk.Button(button_row, text="Add", command=add_clicked).pack(side="left")
tk.Button(button_row, text="Find", command=find_clicked).pack(side="left")
tk.Button(button_row, text="Update visits",command=update_clicked).pack(side="left")
tk.Button(button_row, text="Delete", command=delete_clicked).pack(side="left")
tk.Button(button_row, text="Refresh", command=refresh).pack(side="left")
tk.Button(button_row, text="Total fees", command=total_click).pack(side="left")

DB_NAME.create_table()
members, rejected = logic.load_members("members.csv")
DB_NAME.import_members(members)
refresh()
root.mainloop()
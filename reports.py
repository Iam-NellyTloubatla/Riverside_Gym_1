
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
from array import array 
from datetime import datetime, timedelta
'''calculating numbe of active members, total visits, and other statistics. It also includes functions to sort members by visits, find members by ID, and calculate fees based on plans and visits.'''
OPENING_HOURS =(5,21) # a second tuple: opening and closing hours
PLANS = ("Basic", "Standard", "Premium")
MEMBERSHIP_DAYS = 30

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

import json
from equipment import Equipment
class LoanManager:
    def __init__(self):
        self.equipment_list = []
        self.loans = []
    def add_equipment(self, equipment):
        for i in self.equipment_list:
            if i.equipment_id == equipment.equipment_id:
                print("Equipment ID already exists")
                return False
        self.equipment_list.append(equipment)
        print("Equipment added successfully")
        return True
    def search_equipment(self, search_value):
        results = []
        for item in self.equipment_list:
            if str(item.equipment_id).lower() == str(search_value).lower():
                results.append(item)
            else:
                 if item.equipment_type.lower() == str(search_value).lower():
                    results.append(item)
        return results
    def borrow_equipment(self, borrower_id, equipment_id, checkout_day, due_day):
        if not isinstance(checkout_day, int) or not isinstance(due_day, int):
            print("Days must be integers")
            return False
        if checkout_day < 0 or due_day < checkout_day:
            print("Invalid dates")
            return False
        equipment = None
        for item in self.equipment_list:
            if item.equipment_id == equipment_id:
                equipment = item
                break
        if equipment is None:
            print("Equipment not found")
            return False
        if equipment.status != "Available":
            print("Equipment is not available")
            return False
        active_count = 0
        for loan in self.loans:
            if loan["borrower_id"] == borrower_id and loan["active"]:
                active_count += 1
        if active_count >= 3:
            print("Maximum 3 active loans allowed")
            return False
        new_loan = {
            "borrower_id": borrower_id,
            "equipment_id": equipment_id,
            "checkout_day": checkout_day,
            "due_day": due_day,
            "active": True
        }
        self.loans.append(new_loan)
        equipment.update_status("Loaned")
        print("Equipment borrowed successfully")
        return True
    def return_equipment(self, equipment_id, return_day, damaged):
        if not isinstance(return_day, int) or return_day < 0:
            print("Invalid return day")
            return False
        if not isinstance(damaged, bool):
            print("Invalid damage information")
            return False
        selected_loan = None
        equipment = None
        for loan in self.loans:
            if loan["equipment_id"] == equipment_id and loan["active"]:
                selected_loan = loan
                break
        if selected_loan is None:
            print("Active loan not found")
            return False
        if return_day < selected_loan["checkout_day"]:
            print("Invalid return day")
            return False
        for item in self.equipment_list:
            if item.equipment_id == equipment_id:
                equipment = item
                break
        if equipment is None:
            print("Equipment not found")
            return False
        late_days = return_day - selected_loan["due_day"]
        if late_days < 0:
            late_days = 0
        selected_loan["active"] = False
        selected_loan["late_days"] = late_days
        selected_loan["return_day"] = return_day
        if damaged:
            equipment.update_status("Maintenance")
        else:
            equipment.update_status("Available")
        print("Return completed")
        print("Late days:", late_days)
        return late_days
    def get_overdue_loans(self, current_day):
        if not isinstance(current_day, int) or current_day < 0:
            print("Invalid current day")
            return {}
        overdue = {}
        for loan in self.loans:
            if loan["active"] and current_day > loan["due_day"]:
                borrower = loan["borrower_id"]
                late_days = current_day - loan["due_day"]
                if borrower not in overdue:
                    overdue[borrower] = {
                        "count": 0,
                        "total_late_days": 0,
                        "equipment_ids": []
                    }
                overdue[borrower]["count"] += 1
                overdue[borrower]["total_late_days"] += late_days
                overdue[borrower]["equipment_ids"].append(loan["equipment_id"])
        return overdue

    def count_equipment_by_status(self):
        counts = {
            "Available": 0,
            "Loaned": 0,
            "Maintenance": 0
        }
        for item in self.equipment_list:
            if item.status in counts:
                counts[item.status] += 1
        return counts
    def save_data(self):
        data = {
            "equipment": [],
            "loans": self.loans
        }
        for item in self.equipment_list:
            equipment_data = {
                "equipment_id": item.equipment_id,
                "equipment_type": item.equipment_type,
                "status": item.status
            }
            data["equipment"].append(equipment_data)
        try:
            with open("data.json", "w") as file:
                json.dump(data, file, indent=4)
            print("Data saved successfully")
        except OSError:
            print("Could not save data")
    def load_data(self):
        try:
            with open("data.json", "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            print("Data file not found")
            return False
        except json.JSONDecodeError:
            print("Data file is invalid")
            return False
        new_equipment_list = []
        for item in data["equipment"]:
            equipment = Equipment(
                item["equipment_id"],
                item["equipment_type"],
                item["status"]
            )
            new_equipment_list.append(equipment)
        self.equipment_list = new_equipment_list
        self.loans = data["loans"]
        print("Data loaded successfully")
        return True
def get_integer(message):
    while True:
        try:
            number = int(input(message))
            return number

        except ValueError:
            print("Please enter a valid number")
def show_menu():
    print("\n===== EQUIPMENT LOAN TRACKER =====")
    print("1. Add Equipment")
    print("2. Search Equipment")
    print("3. Display All Equipment")
    print("4. Borrow Equipment")
    print("5. Return Equipment")
    print("6. Show Overdue Loans")
    print("7. Count Equipment Status")
    print("8. Save Data")
    print("9. Load Data")
    print("0. Exit")

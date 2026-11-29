from equipment import Equipment
from loan_manager import LoanManager, show_menu, get_integer

def main():
    manager = LoanManager()
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            equipment_id = input("Enter equipment ID: ")
            equipment_type = input("Enter equipment type: ")
            equipment = Equipment(
                equipment_id,
                equipment_type,
                "Available"
            )
            manager.add_equipment(equipment)
        elif choice == "2":
            search_value = input("Enter equipment ID or type: ")
            results = manager.search_equipment(search_value)
            if len(results) == 0:
                print("No equipment found")
            else:
                for item in results:
                    item.display()
        elif choice == "3":
            if len(manager.equipment_list) == 0:
                print("No equipment available")
            else:
                for item in manager.equipment_list:
                    item.display()
                    print("----------------")
        elif choice == "4":
            borrower_id = input("Enter borrower ID: ")
            equipment_id = input("Enter equipment ID: ")
            checkout_day = get_integer("Enter checkout day: ")
            due_day = get_integer("Enter due day: ")
            manager.borrow_equipment(
                borrower_id,
                equipment_id,
                checkout_day,
                due_day
            )
        elif choice == "5":
            equipment_id = input("Enter equipment ID: ")
            return_day = get_integer("Enter return day: ")
            while True:
                answer = input("Is the equipment damaged? (yes/no): ").lower()
                if answer == "yes":
                    damaged = True
                    break
                elif answer == "no":
                    damaged = False
                    break
                else:
                    print("Please enter yes or no")
            manager.return_equipment(
                equipment_id,
                return_day,
                damaged
            )
        elif choice == "6":
            current_day = get_integer("Enter current day: ")
            overdue = manager.get_overdue_loans(current_day)
            if len(overdue) == 0:
                print("No overdue loans")
            else:
                for borrower in overdue:
                    print("\nBorrower:", borrower)
                    print(
                        "Overdue items:",
                        overdue[borrower]["count"]
                    )
                    print(
                        "Total late days:",
                        overdue[borrower]["total_late_days"]
                    )
                    print(
                        "Equipment IDs:",
                        overdue[borrower]["equipment_ids"]
                    )
        elif choice == "7":
            counts = manager.count_equipment_by_status()
            print("\nEquipment Statistics")
            for status in counts:
                print(status, ":", counts[status])
        elif choice == "8":
            manager.save_data()
        elif choice == "9":
            manager.load_data()
        elif choice == "0":
            print("Thank you for using Equipment Loan Tracker")
            break
        else:
            print("Invalid choice. Please try again")
if __name__ == "__main__":
    main()
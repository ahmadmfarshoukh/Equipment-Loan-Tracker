
class Equipment:
    def __init__(self, equipment_id, equipment_type, status):
        self.equipment_id = equipment_id
        self.equipment_type = equipment_type
        self.status = status
    def update_status(self, new_status):
        if new_status == "Available" or new_status == "Loaned" or new_status == "Maintenance":
            self.status = new_status
            return True
        else:
            print("Invalid status")
            return False
    def display(self):
        print("ID:", self.equipment_id)
        print("Type:", self.equipment_type)
        print("Status:", self.status)
        
        
        
        
        
        




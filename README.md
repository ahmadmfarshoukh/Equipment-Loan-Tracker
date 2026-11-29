Equipment Loan Tracker
Project Description
The Equipment Loan Tracker is a Python application used to manage equipment borrowing and returning. It helps keep track of available equipment, borrowed items, overdue loans, and equipment that needs maintenance.
Main Features
- Add new equipment and prevent duplicate IDs.
- Search for equipment by ID or type.
- Borrow available equipment.
- Return equipment and calculate late days.
- Check overdue loans by borrower.
- Count equipment according to its status.
- Save and load information using a JSON file.
Project Files
 `main.py`: Contains the main program and menu.
 `equipment.py`: Contains the Equipment class.
 `loan_manager.py`: Contains the LoanManager class and its main functions.
 `data.json`: Stores equipment and loan information. It is created when data is saved.
How to Run the Program
1. Install Python 3.
2. Keep the three Python files in the same folder.
3. Open the folder in VS Code.
4. Open the terminal.
5. Run the following command:
No additional Python packages are required.
Menu Options
1. Add Equipment
2. Search Equipment
3. Display All Equipment
4. Borrow Equipment
5. Return Equipment
6. Show Overdue Loans
7. Count Equipment Status
8. Save Data
9. Load Data
0. Exit
How to Test
Run the program and try the different menu options.
Test adding equipment, searching, borrowing, returning, checking overdue loans, and counting equipment statuses.
Also try incorrect inputs, duplicate equipment IDs, negative dates, and the three-active-loan limit.
Finally, test saving and loading data to make sure the information is stored correctly.
Team Contributions
The project was assigned as pair work. I completed the programming, debugging, testing, pseudocode, flowcharts, and documentation independently.
Assistance
ChatGPT was used as a learning and debugging tool to explain Python concepts, exception handling, error messages, and some parts of the pseudocode and flowcharts.

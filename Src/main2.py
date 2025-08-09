import csv
import os


class EmployeeManager:
    def __init__(self, csv_file='employees.csv'):
        self._csv_file = csv_file
        self._employee_data = {}
        self._load_from_disk()

    def _load_from_disk(self):
        # Just skip this if file isn't there
        if not os.path.isfile(self._csv_file):
            return

        with open(self._csv_file, 'r', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                self._employee_data[row['ID']] = {
                    'Name': row['Name'],
                    'Position': row['Position'],
                    'Salary': row['Salary'],
                    'Email': row['Email']
                }

    def _write_all_to_disk(self):
        with open(self._csv_file, 'w', newline='') as f:
            headers = ['ID', 'Name', 'Position', 'Salary', 'Email']
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for emp_id, info in self._employee_data.items():
                writer.writerow({
                    'ID': emp_id,
                    'Name': info['Name'],
                    'Position': info['Position'],
                    'Salary': info['Salary'],
                    'Email': info['Email']
                })

    def _append_single_to_file(self, emp_id, details):
        # Not perfect, might break if headers are missing in a weird case
        file_has_data = os.path.exists(self._csv_file) and os.path.getsize(self._csv_file) > 0

        with open(self._csv_file, 'a', newline='') as f:
            fieldnames = ['ID', 'Name', 'Position', 'Salary', 'Email']
            writer = csv.DictWriter(f, fieldnames=fieldnames)

            if not file_has_data:
                writer.writeheader()

            writer.writerow({
                'ID': emp_id,
                'Name': details['Name'],
                'Position': details['Position'],
                'Salary': details['Salary'],
                'Email': details['Email']
            })

    def add_employee(self):
        print("\n>>> Add New Employee <<<")
        emp_id = input("Enter ID: ").strip()

        if emp_id in self._employee_data:
            print("Oops! Looks like that ID is already in use.")
            return

        name = input("Name: ").strip()
        role = input("Position: ").strip()

        # Salary needs to be a number, but I'm not doing float checks like a pro
        while True:
            raw_salary = input("Salary: ").strip()
            if raw_salary.replace('.', '', 1).isdigit():
                try:
                    salary = float(raw_salary)
                    break
                except:
                    pass
            print("Hmm, that doesn't look like a number.")

        email = input("Email: ").strip()

        self._employee_data[emp_id] = {
            'Name': name,
            'Position': role,
            'Salary': salary,
            'Email': email
        }

        self._append_single_to_file(emp_id, self._employee_data[emp_id])
        print(" Employee added!")

    def view_all_employees(self):
        if not self._employee_data:
            print("\n(No employee data found)")
            return

        print("\n=== Employee List ===")
        print(f"{'ID':<8} {'Name':<22} {'Position':<18} {'Salary':<10} {'Email':<30}")
        for eid, entry in self._employee_data.items():
            print(f"{eid:<8} {entry['Name']:<22} {entry['Position']:<18} {entry['Salary']:<10} {entry['Email']:<30}")

    def edit_employee(self):
        emp_id = input("\nEnter the ID of the employee to edit: ").strip()

        if emp_id not in self._employee_data:
            print("No match found for that ID.")
            return

        emp = self._employee_data[emp_id]
        print("Leave fields empty to keep existing values.")

        new_name = input(f"New Name (was: {emp['Name']}): ").strip()
        new_position = input(f"New Position (was: {emp['Position']}): ").strip()
        new_salary = input(f"New Salary (was: {emp['Salary']}): ").strip()
        new_email = input(f"New Email (was: {emp['Email']}): ").strip()

        # Update only what's provided
        if new_name:
            emp['Name'] = new_name
        if new_position:
            emp['Position'] = new_position
        if new_salary:
            try:
                emp['Salary'] = float(new_salary)
            except ValueError:
                print("Invalid salary entered, skipping salary update.")
        if new_email:
            emp['Email'] = new_email

        self._write_all_to_disk()
        print("Employee info updated.")

    def delete_employee(self):
        emp_id = input("\nEnter the ID of the employee to remove: ").strip()

        if emp_id not in self._employee_data:
            print("Sorry, no employee found with that ID.")
            return

        # Yep, one last confirmation just to be safe
        confirm = input(f"Are you sure you want to delete '{self._employee_data[emp_id]['Name']}'? (Y/N): ").lower()
        if confirm != 'y':
            print("Cancelled.")
            return

        del self._employee_data[emp_id]
        self._write_all_to_disk()
        print("Employee removed.")

    def search_employee(self):
        emp_id = input("\nSearch by ID: ").strip()

        emp = self._employee_data.get(emp_id)
        if not emp:
            print("Couldn’t find anyone with that ID.")
            return

        print("\n-- Employee Found --")
        print(f"ID      : {emp_id}")
        print(f"Name    : {emp['Name']}")
        print(f"Position: {emp['Position']}")
        print(f"Salary  : {emp['Salary']}")
        print(f"Email   : {emp['Email']}")


def show_menu():
    print("\n===== Employee Manager =====")
    print("1. Add New Employee")
    print("2. View All Employees")
    print("3. Edit Employee Info")
    print("4. Delete Employee")
    print("5. Search Employee by ID")
    print("6. Exit")


def main():
    manager = EmployeeManager()

    while True:
        show_menu()
        option = input("Pick an option (1-6): ").strip()

        if option == '1':
            manager.add_employee()
        elif option == '2':
            manager.view_all_employees()
        elif option == '3':
            manager.edit_employee()
        elif option == '4':
            manager.delete_employee()
        elif option == '5':
            manager.search_employee()
        elif option == '6':
            print("Goodbye!")
            break
        else:
            print("That's not a valid option. Try 1 to 6.")


if __name__ == '__main__':
    main()

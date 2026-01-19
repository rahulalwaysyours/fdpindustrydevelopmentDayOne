class Employee:
    def __init__(self, name = 'NA', salary = -1):
        self.name = name
        self.salary = salary

    def increment_salary(self, amount): #public method to increment salary
        self.salary += amount

class PrivateEmployee(Employee): # Inheriting from Employee class
    def __init__(self, name = 'NA', salary = -1):
        super().__init__(name, salary) # Call the parent constructor
        self.__salary = salary  # Private attribute

    def get_salary(self):
        return self.__salary
    
    def get_public_salary(self):
        return self.salary

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
            # keep public attribute in sync for compatibility
            self.salary = salary
        else:
            print("Salary cannot be negative.")

    def set_name(self, name):
        self.name = name

    def increment_salary(self, amount):
        """Override to increment the private salary and keep public salary in sync."""
        if amount < 0:
            print("Increment amount cannot be negative.")
            return
        
        super().increment_salary(amount)  # Call parent method to update public salary
        self.__salary += amount  # Update private salary

    def print_public_salary(self):
        print(f"Public Salary: {self.salary}")

employee = PrivateEmployee("Rahul Kesarwani")
employee.set_salary(50000)
print(employee.get_salary())  # Output: 50000
employee.set_salary(-1000)  # Output: Salary cannot be negative.

employee2 = PrivateEmployee()
print(employee2.name)  # Output: NA
print(employee2.get_salary())  # Output: -1

employee2.set_name("Aditi Gupta")
employee2.set_salary(60000)
print(employee2.name)  # Output: Aditi Gupta
print(employee2.get_salary())  # Output: 60000

employee2.increment_salary(5000)
print(employee2.get_salary())  # Output: 65000

employee2.increment_salary(5000)
print(employee2.get_salary())  # Output: 70000 

class Administrator:
    def __init__(self, admin_name):
        self.admin_name = admin_name

    def display_admin(self):
        print(f"Administrator Name: {self.admin_name}")

class HeadAdministrator(Administrator):
    def __init__(self, admin_name, level):
        super().__init__(admin_name) # Call the parent constructor
        self._level = level # Protected attribute

    def display_admin(self):
        super().display_admin()
        print(f"Level: {self._level}")

class SuperAdmin(HeadAdministrator):
    def __init__(self, admin_name, level, permissions):
        super().__init__(admin_name, level) # Call the parent constructor
        self.__permissions = permissions # Private attribute

    def display_admin(self):
        super().display_admin()
        print(f"Permissions: {', '.join(self.__permissions)}")

head_admin = HeadAdministrator("Aditi Kesarwani", "Senior")
head_admin.display_admin()
# Output:   # Administrator Name: Aditi Kesarwani
#           # Level: Senior

common_admin = Administrator("Vikram Singh")
common_admin.display_admin()
# Output:   # Administrator Name: Vikram Singh

super_admin = SuperAdmin("Rohit Kesarwani", "Lead", ["read", "write", "execute"])
super_admin.display_admin()
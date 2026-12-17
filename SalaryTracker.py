# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Class: Employee
# Tracks an employee's name, job level, and salary using properties to
# enforce type checks, valid levels, promotions only, and minimum salaries.
# ---------------------------------------------------------------------------
class Employee:
    # -----------------------------------------------------------------------
    # Class attribute: minimum base salary for each valid employee level
    # -----------------------------------------------------------------------
    _base_salaries = {
        'trainee': 1000,
        'junior': 2000,
        'mid-level': 3000,
        'senior': 4000,
    }

    # -----------------------------------------------------------------------
    # Constructor: sets name and level (which also sets the initial salary)
    # -----------------------------------------------------------------------
    def __init__(self, name, level):
        self.name = name
        self.level = level

    # -----------------------------------------------------------------------
    # String representations: user-friendly (__str__) and developer (__repr__)
    # -----------------------------------------------------------------------
    def __str__(self):
        return f'{self.name}: {self.level}'

    def __repr__(self):
        return f'Employee({self.name!r}, {self.level!r})'

    # -----------------------------------------------------------------------
    # Property: name
    # Gets or validates and sets the employee's name (must be a string).
    # -----------------------------------------------------------------------
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_name):
        if not isinstance(new_name, str):
            raise TypeError("'name' must be a string.")
        self._name = new_name

    # -----------------------------------------------------------------------
    # Property: level
    # Gets or updates the employee's level. Prevents invalid levels,
    # duplicate levels, or demotions, and updates salary to the new base.
    # -----------------------------------------------------------------------
    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, new_level):
        if not isinstance(new_level, str):
            raise TypeError("'level' must be a string.")
        if new_level not in Employee._base_salaries:
            raise ValueError(f"Invalid value '{new_level}' for 'level' attribute.")
        if hasattr(self, '_level'):
            if new_level == self.level:
                raise ValueError(f"'{self.level}' is already the selected level.")
            if Employee._base_salaries[new_level] < Employee._base_salaries[self.level]:
                raise ValueError("Cannot change to lower level.")
        self._level = new_level
        self.salary = Employee._base_salaries[new_level]

    # -----------------------------------------------------------------------
    # Property: salary
    # Gets or updates the employee's salary, ensuring it is a number and at
    # least the minimum base salary for the current level.
    # -----------------------------------------------------------------------
    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, new_salary):
        if not isinstance(new_salary, (int, float)):
            raise TypeError("'salary' must be a number.")
        if new_salary < Employee._base_salaries[self.level]:
            raise ValueError(f'Salary cannot be lower than minimum salary ${Employee._base_salaries[self.level]:.2f}.')
        self._salary = new_salary

# ---------------------------------------------------------------------------
# Example usage: create an employee, promote them, and give them a raise
# ---------------------------------------------------------------------------
charlie_brown = Employee('Charlie Brown', 'trainee')
print(charlie_brown)
print(f'Base salary: ${charlie_brown.salary:.2f}')

charlie_brown.level = 'junior'
print(charlie_brown)
print(f'Base salary: ${charlie_brown.salary:.2f}')

charlie_brown.salary = 2550.5
print(f'New salary: ${charlie_brown.salary:.2f}')
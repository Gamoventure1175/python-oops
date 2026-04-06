from datetime import datetime
from employee import BaseEmployee, Intern, ContractualEmployee, FullTimeEmployee


class EmployeeNotExists(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class GamoventureCompany:
    def __init__(self):
        self._employees: list[BaseEmployee] = list()
        self.established_date = datetime.strptime("2004/03/18", "%Y/%m/%d")
        self.name = "Gamoventure"

    def _employee_exists(self, id: int = -1, name: str = "") -> BaseEmployee | None:
        for employee in self._employees:
            if id == employee.id or name == employee.name:
                return employee

        return None

    def employee_info(self, name: str) -> str:
        searched_employee = self._employee_exists(name=name)
        if not searched_employee:
            raise EmployeeNotExists(f"Employee with {name} does not exist")
        return str(searched_employee)

    def company_info(self):
        return f"""
Name: {self.name}
Established: {self.established_date}    
    """

    def add_new_employee(self, employee: BaseEmployee):
        self._employees.append(employee)

    def employee_expense(self, name: str) -> int:
        employee = self._employee_exists(name=name)
        if not employee:
            raise EmployeeNotExists(f"Employee {self.name} does not exist")
        return employee.total_pay()


gamoventure = GamoventureCompany()
intern = Intern(
    name="Gaurav Abhiman Mahajan",
    joining_date=datetime.strptime("2026/02/18", "%Y/%m/%d"),
    stipend=15000,
)

contract_employee = ContractualEmployee(
    name="Piyush Abhiman Mahajan",
    joining_date=datetime.strptime("2025/02/18", "%Y/%m/%d"),
    hourly_rate=3000,
    total_hours=360,
)

fulltime = FullTimeEmployee(
    name="Asha Abhiman Mahajan",
    joining_date=datetime.strptime("2024/06/22", "%Y/%m/%d"),
    base_salary=60000,
    bonuses=5000,
)

gamoventure.add_new_employee(intern)
gamoventure.add_new_employee(contract_employee)
gamoventure.add_new_employee(fulltime)

print(gamoventure.employee_info("Gaurav Abhiman Mahajan"))
print(gamoventure.employee_expense("Gaurav Abhiman Mahajan"))

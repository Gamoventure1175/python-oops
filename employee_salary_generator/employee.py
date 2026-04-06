from datetime import datetime, date

last_id = 0


# Maybe I could I have used an abc over here but I don't know the syntax to do so yet
class BaseEmployee:
    def __init__(self, name: str, joining_date: datetime = datetime.now(), **kwargs):
        global last_id
        last_id += 1

        self.id = last_id
        self.name = name
        self.joining_date = joining_date
        super().__init__(**kwargs)

    def time_spent(self) -> int:
        "Calculate the time spent by the employee in the company"
        return 0

    def total_pay(self) -> int:
        "Calculates the base salary"
        return 0

    def __repr__(self) -> str:
        return f"""
ID: {self.id}
Name: {self.name}
Joining date: {self.joining_date}
    """


class ContractualEmployee(BaseEmployee):
    def __init__(self, hourly_rate=0, total_hours=180, **kwargs):
        super().__init__(**kwargs)
        self.hourly_rate = hourly_rate
        self.total_hours = total_hours

    def total_pay(self):
        return self.hourly_rate * self.time_spent()

    def time_spent(self) -> int:
        now = datetime.now()
        hours_since_joining = (now - self.joining_date).days * 24

        if hours_since_joining > self.total_hours:
            return self.total_hours

        return hours_since_joining


class Intern(BaseEmployee):
    def __init__(self, stipend: int = 0, months=6, **kwargs):
        super().__init__(**kwargs)
        self.stipend = stipend
        self.months = months

    def time_spent(self) -> int:
        now = datetime.now()
        months_since_joining = (now.year - self.joining_date.year) * 12 + (
            now.month - self.joining_date.month
        )
        if months_since_joining > self.months:
            return self.months

        return months_since_joining

    def total_pay(self) -> int:
        return self.stipend * self.time_spent()


class FullTimeEmployee(BaseEmployee):
    def __init__(self, bonuses=0, base_salary=0, **kwargs):
        super().__init__(**kwargs)
        self.bonuses = bonuses
        self.base_salary = base_salary

    def time_spent(self) -> int:
        now = datetime.now()
        months_since_joining = (now.year - self.joining_date.year) * 12 + (
            now.month - self.joining_date.month
        )
        return months_since_joining

    def total_pay(self) -> int:
        return (self.base_salary + self.bonuses) * self.time_spent()


employee_type = {
    "full-time": FullTimeEmployee,
    "intern": Intern,
    "contractual": ContractualEmployee,
}

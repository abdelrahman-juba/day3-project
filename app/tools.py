import json

from langchain.tools import tool

from app.settings import settings


"""Track 2 tools. Implement them over data/employees.json."""
from langchain.tools import tool


@tool
def get_employee(employee_id: str) -> str:
    """Look up an employee: name, years of service, leave balance, probation, manager."""
    raise NotImplementedError


@tool
def submit_leave(employee_id: str, start_date: str, working_days: int) -> str:
    """Submit an annual leave request. NEEDS APPROVAL above 5 working days.
    Refuse if the balance is not enough."""
    raise NotImplementedError


@tool
def submit_expense(employee_id: str, amount_egp: float, category: str, description: str) -> str:
    """Submit an expense claim. NEEDS APPROVAL above 2,000 EGP."""
    raise NotImplementedError

"""Deterministic calendar/business-day deadline tool."""
from datetime import date
from src.domain.legal.deadline_calculator import add_days

def calculate_deadline(start_date:str,days:int,business_days:bool=False,holidays:set[date]|None=None)->str:
    start=date.fromisoformat(start_date)
    return add_days(start,days,business_days=business_days,holidays=holidays).isoformat()

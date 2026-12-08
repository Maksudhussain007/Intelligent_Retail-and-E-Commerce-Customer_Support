"""Deterministic calendar and business-day calculations."""
from datetime import date,timedelta
def add_days(start:date,days:int,business_days:bool=False)->date:
    if days<0: raise ValueError("days must be non-negative")
    cur=start; n=0
    while n<days:
        cur+=timedelta(days=1)
        if not business_days or cur.weekday()<5:n+=1
    return cur

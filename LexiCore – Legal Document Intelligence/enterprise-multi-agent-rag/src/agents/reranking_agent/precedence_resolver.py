from datetime import date
def order_versions(records:list[dict],on_date:date|None=None)->list[dict]:
 valid=[]
 for r in records:
  d=date.fromisoformat(str(r.get("effective_date","0001-01-01"))[:10])
  if on_date is None or d<=on_date:valid.append((d,r))
 return [dict(r,precedence_position=i+1,precedence_note="later effective date; verify contractual order-of-precedence") for i,(_,r) in enumerate(sorted(valid,key=lambda x:x[0],reverse=True))]

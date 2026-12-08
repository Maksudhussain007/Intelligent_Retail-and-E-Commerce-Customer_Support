def retrieve_related(clause:dict,definitions:dict,references:list[dict],requirement:dict|None=None)->dict:
 used=[k for k in definitions if k.casefold() in str(clause.get("text","")).casefold()]; linked=[r for r in references if str(r.get("clause_number","")) in str(clause.get("text",""))]
 return {"clause":clause,"definitions":{k:definitions[k] for k in used},"cross_references":linked,"requirement":requirement}

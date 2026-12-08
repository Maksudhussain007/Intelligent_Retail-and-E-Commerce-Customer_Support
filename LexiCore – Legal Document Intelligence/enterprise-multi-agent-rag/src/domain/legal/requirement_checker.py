def check_required_terms(text:str,required_terms:list[str])->dict:
 present=[x for x in required_terms if x.casefold() in text.casefold()]; missing=[x for x in required_terms if x.casefold() not in text.casefold()]
 return {"present":present,"missing":missing,"preliminary_status":"Needs human review" if missing else "Partially satisfied"}

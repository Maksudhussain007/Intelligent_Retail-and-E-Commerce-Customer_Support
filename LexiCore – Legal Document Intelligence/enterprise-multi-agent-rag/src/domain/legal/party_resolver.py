def normalize_party(name:str)->str:return " ".join((name or "").strip().split())
def resolve_party(name:str,parties:list[str])->str|None:
 n=normalize_party(name).casefold(); return next((p for p in parties if normalize_party(p).casefold()==n),None)

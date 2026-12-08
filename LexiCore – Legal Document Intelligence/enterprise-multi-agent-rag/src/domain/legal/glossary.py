DEFAULT_GLOSSARY={"indemnify":"compensate for specified loss or liability","force majeure":"contractual allocation of specified extraordinary events"}
def lookup(term:str,glossary:dict|None=None)->str|None:return (glossary or DEFAULT_GLOSSARY).get((term or "").strip().lower())

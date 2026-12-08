"""Keyword retrieval wrapper for exact clause and article references."""
def retrieve(index,tenant_id:str,matter_id:str,query:str,limit:int=10)->list[dict]:
    return index.search(tenant_id,matter_id,query,limit)

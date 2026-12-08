"""Tenant- and matter-filtered vector retrieval adapter."""
def retrieve(store,embedding:list[float],tenant_id:str,matter_id:str,limit:int=8)->list[dict]:
    if not tenant_id or not matter_id:raise ValueError("tenant and matter scope are mandatory")
    return store.query(embedding,tenant_id=tenant_id,matter_id=matter_id,n_results=limit)

"""Tenant-scoped repository adapter; replace with SQLAlchemy implementation for deployment."""
from threading import RLock
class Repository:
    def __init__(self): self._rows={}; self._lock=RLock()
    def put(self,tenant_id,item_id,value):
        if not tenant_id or not item_id: raise ValueError("tenant and id required")
        with self._lock:self._rows[(tenant_id,item_id)]=value
        return value
    def get(self,tenant_id,item_id):
        with self._lock:return self._rows.get((tenant_id,item_id))
    def list(self,tenant_id):
        with self._lock:return [v for (t,_),v in self._rows.items() if t==tenant_id]

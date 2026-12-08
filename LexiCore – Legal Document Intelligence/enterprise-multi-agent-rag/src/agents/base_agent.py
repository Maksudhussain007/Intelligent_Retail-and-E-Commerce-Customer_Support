"""Common structural protocol for stateful platform agents."""
from typing import Protocol,TypedDict,Any
class AgentState(TypedDict,total=False):
    tenant_id:str;user_id:str;role:str;matter_id:str;query:str;execution_trace:list[dict[str,Any]]
class BaseAgent(Protocol):
    name:str
    def run(self,state:dict)->dict: ...

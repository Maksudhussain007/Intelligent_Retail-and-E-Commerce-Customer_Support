"""Supervisor agent: intent classification, planning and delegation."""
from .intent_classifier import classify_intent
from .task_planner import plan_tasks
from .agent_router import route_intent
class SupervisorAgent:
    def run(self,state:dict)->dict:
        out=dict(state);intent=classify_intent(out.get("query",""));out.update({"intent":intent,"task_plan":plan_tasks(intent),"agent_route":route_intent(intent)})
        out.setdefault("execution_trace",[]).append({"agent":"Supervisor","intent":intent,"status":"routed"})
        return out

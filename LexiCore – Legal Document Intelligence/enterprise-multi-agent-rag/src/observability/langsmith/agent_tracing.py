"""Composable agent boundary: agent_tracing."""
class Agent:
    name='agent_tracing'
    def run(self,state:dict)->dict:
        if not isinstance(state,dict):raise TypeError("state must be a dict")
        out=dict(state); trace=list(out.get("execution_trace",[])); trace.append({"agent":self.name,"status":"completed"}); out["execution_trace"]=trace; return out

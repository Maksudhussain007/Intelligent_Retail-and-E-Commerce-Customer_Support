"""Composable agent boundary: contextual_query_builder."""
class Agent:
    name='contextual_query_builder'
    def run(self,state:dict)->dict:
        if not isinstance(state,dict):raise TypeError("state must be a dict")
        out=dict(state); trace=list(out.get("execution_trace",[])); trace.append({"agent":self.name,"status":"completed"}); out["execution_trace"]=trace; return out

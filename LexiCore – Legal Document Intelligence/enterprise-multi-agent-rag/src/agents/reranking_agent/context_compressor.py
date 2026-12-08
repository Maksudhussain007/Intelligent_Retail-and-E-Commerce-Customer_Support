"""Composable agent boundary: context_compressor."""
class Agent:
    name='context_compressor'
    def run(self,state:dict)->dict:
        if not isinstance(state,dict):raise TypeError("state must be a dict")
        out=dict(state); trace=list(out.get("execution_trace",[])); trace.append({"agent":self.name,"status":"completed"}); out["execution_trace"]=trace; return out

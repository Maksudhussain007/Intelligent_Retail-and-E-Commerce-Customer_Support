"""Composable agent boundary: parent_document_retriever."""
class Agent:
    name='parent_document_retriever'
    def run(self,state:dict)->dict:
        if not isinstance(state,dict):raise TypeError("state must be a dict")
        out=dict(state); trace=list(out.get("execution_trace",[])); trace.append({"agent":self.name,"status":"completed"}); out["execution_trace"]=trace; return out

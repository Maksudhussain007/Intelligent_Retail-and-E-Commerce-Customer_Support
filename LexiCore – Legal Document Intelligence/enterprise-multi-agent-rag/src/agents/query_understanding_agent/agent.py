"""Query understanding agent normalizes and classifies user questions."""
from .query_classifier import classify_query
from .query_expander import expand_query
class QueryUnderstandingAgent:
    def run(self,state:dict)->dict:
        out=dict(state);query=" ".join(out.get("query","").split());out["query_intent"]=classify_query(query);out["rewritten_query"]=expand_query(query)
        out.setdefault("execution_trace",[]).append({"agent":"Query Understanding","status":"completed"})
        return out

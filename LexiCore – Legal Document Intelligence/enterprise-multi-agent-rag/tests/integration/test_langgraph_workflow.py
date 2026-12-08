"""Workflow step: test_langgraph_workflow."""
def run(state:dict)->dict:
    if not isinstance(state,dict):raise TypeError("state must be a dict")
    out=dict(state); out.setdefault("workflow_steps",[]).append('test_langgraph_workflow'); return out

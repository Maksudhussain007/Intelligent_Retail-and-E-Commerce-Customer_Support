"""Workflow step: evaluation_pipeline."""
def run(state:dict)->dict:
    if not isinstance(state,dict):raise TypeError("state must be a dict")
    out=dict(state); out.setdefault("workflow_steps",[]).append('evaluation_pipeline'); return out

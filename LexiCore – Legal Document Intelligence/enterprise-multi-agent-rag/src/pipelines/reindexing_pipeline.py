"""Workflow step: reindexing_pipeline."""
def run(state:dict)->dict:
    if not isinstance(state,dict):raise TypeError("state must be a dict")
    out=dict(state); out.setdefault("workflow_steps",[]).append('reindexing_pipeline'); return out

"""Workflow step: end_to_end_rag_pipeline."""
def run(state:dict)->dict:
    if not isinstance(state,dict):raise TypeError("state must be a dict")
    out=dict(state); out.setdefault("workflow_steps",[]).append('end_to_end_rag_pipeline'); return out

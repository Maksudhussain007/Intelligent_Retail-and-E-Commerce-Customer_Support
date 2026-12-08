"""Workflow step: multi_hop_rag_workflow."""
def run(state:dict)->dict:
    if not isinstance(state,dict):raise TypeError("state must be a dict")
    out=dict(state); out.setdefault("workflow_steps",[]).append('multi_hop_rag_workflow'); return out

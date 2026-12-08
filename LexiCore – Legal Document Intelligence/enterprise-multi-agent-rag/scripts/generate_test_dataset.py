"""Generate small synthetic legal evaluation fixtures."""
import json
from pathlib import Path

def generate(path="data/evaluation/legal_golden_dataset.json"):
    items=[{"id":"synthetic-1","question":"What is the payment period?","evidence":"Customer shall pay undisputed invoices within thirty days.","expected_terms":["thirty days"]},{"id":"synthetic-2","question":"Is this agreement enforceable?","evidence":"","expected_abstention":True}]
    target=Path(path);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(json.dumps({"description":"Synthetic fixtures, not legal authority","items":items},indent=2)+"\n");return target
if __name__=="__main__":print(generate())

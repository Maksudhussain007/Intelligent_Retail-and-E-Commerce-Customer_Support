"""Reciprocal-rank fusion of semantic and exact-term candidate lists."""
def fuse(semantic:list[dict],keyword:list[dict],k:int=60)->list[dict]:
    scores={};rows={}
    for ranking in (semantic,keyword):
        for rank,row in enumerate(ranking,1):
            key=row.get("id") or row.get("document_id") or str(hash(row.get("text","")))
            scores[key]=scores.get(key,0)+1/(k+rank);rows[key]=row
    return [dict(rows[key],fusion_score=score) for key,score in sorted(scores.items(),key=lambda x:x[1],reverse=True)]

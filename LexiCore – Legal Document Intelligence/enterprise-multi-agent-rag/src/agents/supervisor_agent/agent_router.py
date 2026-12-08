"""Route only to registered agent names."""
ROUTES={"contract_question":["Query Understanding","Retrieval","Reranking","Answer Generation","Validation"],"risk_review":["Ingestion","Indexing","Retrieval","Reranking","Answer Generation","Validation"],"compliance_check":["Retrieval","Reranking","Answer Generation","Validation"],"contract_comparison":["Ingestion","Indexing","Answer Generation","Validation"]}
def route_intent(intent:str)->list[str]:return ROUTES.get(intent,[])

"""Create a transparent plan for a supported legal request."""
def plan_tasks(intent:str)->list[str]:
    plans={"contract_question":["understand_query","retrieve_matter_evidence","rerank_by_relevance_and_precedence","generate_cited_answer","validate_citations"],"risk_review":["extract_clauses","extract_obligations","compare_playbook","aggregate_risk","escalate_to_reviewer"],"compliance_check":["retrieve_requirements","retrieve_contract_evidence","map_requirement_candidates","validate_citations","human_compliance_review"],"contract_comparison":["align_versions","compute_text_diff","summarize_changes","human_review"]}
    return plans.get(intent,["clarify_scope_or_refuse"])

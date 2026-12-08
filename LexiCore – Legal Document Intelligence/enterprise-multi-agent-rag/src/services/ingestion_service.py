"""Document ingestion orchestration shared by API and workers."""
from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
from src.agents.indexing_agent.agent import IndexingAgent

def prepare_document(text:str,filename:str,tenant_id:str,matter_id:str,document_id:str,version:str="1")->dict:
    if not tenant_id or not matter_id:raise ValueError("tenant and matter scope are mandatory")
    state={"document_text":text,"filename":filename,"tenant_id":tenant_id,"matter_id":matter_id,"document_id":document_id,"version":version}
    state=DocumentIngestionAgent().run(state)
    return IndexingAgent().run(state)

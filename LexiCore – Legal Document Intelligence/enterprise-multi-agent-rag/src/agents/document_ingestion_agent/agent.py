"""Document ingestion agent for text extraction, cleaning and classification."""
from .content_cleaner import clean_text
from .document_classifier import classify_document
from .duplicate_detector import content_hash
from .metadata_extractor import extract_metadata
class DocumentIngestionAgent:
    def run(self,state:dict)->dict:
        out=dict(state);text=clean_text(out.get("document_text",""));out["document_text"]=text
        out["document_type"]=classify_document(out.get("filename",""),text);out["content_hash"]=content_hash(text);out["extracted_metadata"]=extract_metadata(text)
        out.setdefault("execution_trace",[]).append({"agent":"Document Ingestion","status":"completed" if text else "failed"})
        return out

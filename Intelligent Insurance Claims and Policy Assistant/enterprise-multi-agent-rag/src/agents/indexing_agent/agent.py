"""Agent 03: Indexing Agent."""

from typing import Any

from src.agents.base_agent import BaseAgent
from src.agents.indexing_agent.chunking_strategy_selector import (
    ChunkQualityChecker,
    ChunkingStrategySelector,
    EmbeddingGenerator,
    IndexValidator,
    MetadataEnricher,
    VectorIndexManager,
)
from src.agents.indexing_agent.schemas import IndexingAgentOutput
from src.chunking.chunker_factory import ChunkerFactory


class IndexingAgent(BaseAgent):
    name = "indexing_agent"

    def __init__(self, store=None, embedder=None) -> None:
        self.strategy_selector = ChunkingStrategySelector()
        self.quality_checker = ChunkQualityChecker()
        self.enricher = MetadataEnricher()
        self.emb_gen = EmbeddingGenerator(embedder=embedder)
        self.index_manager = VectorIndexManager(store=store)
        self.validator = IndexValidator()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        tenant_id = str(payload["tenant_id"])
        document_id = str(payload["document_id"])
        document_type = str(payload.get("document_type", "policy_wording"))
        text = str(payload.get("cleaned_text", ""))
        base_meta = {
            "tenant_id": tenant_id,
            "document_id": document_id,
            "policy_id": payload.get("policy_id") or "",
            "document_type": document_type,
            "document_name": payload.get("filename", "Policy Document"),
            "version": payload.get("version", "1.0"),
        }

        strategy = payload.get("strategy") or self.strategy_selector.select(document_type)
        chunker = ChunkerFactory.create(strategy)
        pages = payload.get("pages") or [{"page_number": 1, "text": text}]

        all_chunks = []
        for page in pages:
            p_text = page.get("text", "").strip()
            if not p_text:
                continue
            p_num = int(page.get("page_number", 1))
            p_chunks = chunker.chunk(p_text, metadata={**base_meta, "page_number": p_num})
            for ch in p_chunks:
                ch.chunk_index = len(all_chunks)
                all_chunks.append(ch)

        valid_chunks = self.quality_checker.filter_valid(all_chunks)
        enriched = self.enricher.enrich(valid_chunks, base_meta)
        vectors = self.emb_gen.generate(enriched)
        col_name, ids = self.index_manager.index(tenant_id, document_id, enriched, vectors)
        is_valid = self.validator.validate(self.index_manager.store, col_name, len(ids))

        out = IndexingAgentOutput(
            strategy_used=strategy,
            total_chunks=len(enriched),
            indexed_ids=ids,
            index_valid=is_valid,
            collection_name=col_name,
        ).model_dump()
        out["chunks"] = [
            {
                "chunk_index": c.chunk_index,
                "content": c.content,
                "section": c.section,
                "clause_number": c.clause_number,
                "heading_path": c.heading_path,
                "page_number": c.page_number,
                "chunk_role": c.chunk_role,
                "token_count": c.token_count,
                "vector_id": ids[i] if i < len(ids) else None,
                "metadata": c.metadata,
            }
            for i, c in enumerate(enriched)
        ]
        return out

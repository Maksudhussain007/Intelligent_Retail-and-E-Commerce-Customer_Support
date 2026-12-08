"""Insurance entity and relationship extraction + graph builder/indexer/search."""

from typing import Any

from src.knowledge_graph.neo4j_client import Neo4jClient


class KGEntityExtractor:
    def extract(self, policy_id: str, clauses: list[dict[str, Any]]) -> list[dict[str, Any]]:
        entities = [{"id": policy_id, "label": "Policy", "properties": {"policy_id": policy_id}}]
        for i, cl in enumerate(clauses):
            role = cl.get("chunk_role", "general")
            entities.append(
                {
                    "id": f"{policy_id}:clause:{i}",
                    "label": role.capitalize(),
                    "properties": {"section": cl.get("section"), "clause_number": cl.get("clause_number")},
                }
            )
        return entities


class RelationshipExtractor:
    def extract(self, policy_id: str, clauses: list[dict[str, Any]]) -> list[tuple[str, str, str]]:
        rels: list[tuple[str, str, str]] = []
        for i, cl in enumerate(clauses):
            role = (cl.get("chunk_role") or "general").upper()
            rel = "HAS_EXCLUSION" if role == "EXCLUSION" else ("AMENDED_BY" if role == "ENDORSEMENT" else "HAS_CLAUSE")
            rels.append((policy_id, rel, f"{policy_id}:clause:{i}"))
        return rels


class KnowledgeGraphBuilder:
    def __init__(self, client: Neo4jClient | None = None) -> None:
        self.client = client or Neo4jClient()
        self.entities = KGEntityExtractor()
        self.rels = RelationshipExtractor()

    def build_for_policy(self, policy_id: str, clauses: list[dict[str, Any]]) -> int:
        ents = self.entities.extract(policy_id, clauses)
        for e in ents:
            self.client.upsert_node(e["id"], e["label"], e["properties"])
        rels = self.rels.extract(policy_id, clauses)
        for s, r, d in rels:
            self.client.upsert_edge(s, r, d)
        return len(rels)


class GraphIndexer(KnowledgeGraphBuilder):
    pass


class GraphSearch:
    def __init__(self, client: Neo4jClient) -> None:
        self.client = client

    def search_policy_relations(self, policy_id: str) -> list[dict[str, Any]]:
        return self.client.get_neighbors(policy_id)

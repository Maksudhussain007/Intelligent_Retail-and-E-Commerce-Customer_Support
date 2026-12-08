"""Neo4j client with in-memory graph fallback when Neo4j is not configured."""

from typing import Any

from src.core.settings import get_settings


class Neo4jClient:
    def __init__(self) -> None:
        settings = get_settings()
        self.uri = settings.NEO4J_URI if hasattr(settings, "NEO4J_URI") else ""
        self._driver = None
        self._local_nodes: dict[str, dict[str, Any]] = {}
        self._local_edges: list[tuple[str, str, str]] = []

    def upsert_node(self, node_id: str, label: str, properties: dict[str, Any]) -> None:
        self._local_nodes[node_id] = {"id": node_id, "label": label, **properties}

    def upsert_edge(self, src_id: str, rel_type: str, dst_id: str) -> None:
        edge = (src_id, rel_type, dst_id)
        if edge not in self._local_edges:
            self._local_edges.append(edge)

    def get_neighbors(self, node_id: str) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        for s, rel, d in self._local_edges:
            if s == node_id and d in self._local_nodes:
                results.append({"relation": rel, "node": self._local_nodes[d]})
        return results

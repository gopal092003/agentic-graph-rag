# packages/graph/mapper.py

from typing import Dict, Any, List


def map_node(record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize Neo4j node record.
    """
    node = record.get("n") or record.get("node") or {}
    return {
        "id": node.get("id"),
        "labels": node.get("labels", []),
        "properties": node,
    }


def map_relationship(record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize Neo4j relationship record.
    """
    rel = record.get("r") or record.get("relationship") or {}
    return {
        "type": rel.get("type"),
        "properties": rel,
    }


def map_path(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Map list of query results into structured graph format.
    """
    results = []
    for r in records:
        results.append(
            {
                "source": map_node({"n": r.get("a")}),
                "relationship": map_relationship({"r": r.get("r")}),
                "target": map_node({"n": r.get("b")}),
            }
        )
    return results
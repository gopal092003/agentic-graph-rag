# packages/graph/queries.py

from typing import Dict, Any, Optional


def build_match_query(
    label: str,
    filters: Optional[Dict[str, Any]] = None,
    limit: int = 10,
) -> str:
    """
    Build a simple MATCH query with optional filters.
    """
    where_clause = ""
    if filters:
        conditions = []
        for key, value in filters.items():
            if isinstance(value, str):
                conditions.append(f"n.{key} = '{value}'")
            else:
                conditions.append(f"n.{key} = {value}")
        where_clause = "WHERE " + " AND ".join(conditions)

    query = f"""
    MATCH (n:{label})
    {where_clause}
    RETURN n
    LIMIT {limit}
    """
    return query.strip()


def build_relationship_query(
    source_label: str,
    rel_type: str,
    target_label: str,
    limit: int = 10,
) -> str:
    """
    Build a query for traversing relationships.
    """
    query = f"""
    MATCH (a:{source_label})-[r:{rel_type}]->(b:{target_label})
    RETURN a, r, b
    LIMIT {limit}
    """
    return query.strip()


def build_id_lookup_query(node_id: str) -> str:
    """
    Lookup node by id property.
    """
    return f"""
    MATCH (n)
    WHERE n.id = '{node_id}'
    RETURN n
    LIMIT 1
    """.strip()
# packages/graph/schema.py

from typing import Dict, List, Optional


class NodeSchema:
    """
    Represents a node type in the ontology.
    """

    def __init__(
        self,
        label: str,
        properties: Optional[List[str]] = None,
    ) -> None:
        self.label = label
        self.properties = properties or []


class RelationshipSchema:
    """
    Represents a relationship type in the ontology.
    """

    def __init__(
        self,
        rel_type: str,
        source: str,
        target: str,
        properties: Optional[List[str]] = None,
    ) -> None:
        self.rel_type = rel_type
        self.source = source
        self.target = target
        self.properties = properties or []


class GraphSchema:
    """
    In-memory schema representation.
    """

    def __init__(self) -> None:
        self.nodes: Dict[str, NodeSchema] = {}
        self.relationships: List[RelationshipSchema] = []

    def add_node(self, node: NodeSchema) -> None:
        self.nodes[node.label] = node

    def add_relationship(self, rel: RelationshipSchema) -> None:
        self.relationships.append(rel)

    def get_node(self, label: str) -> Optional[NodeSchema]:
        return self.nodes.get(label)

    def to_dict(self) -> Dict:
        return {
            "nodes": {
                label: node.properties for label, node in self.nodes.items()
            },
            "relationships": [
                {
                    "type": r.rel_type,
                    "source": r.source,
                    "target": r.target,
                    "properties": r.properties,
                }
                for r in self.relationships
            ],
        }
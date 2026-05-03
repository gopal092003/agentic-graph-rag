# apps/ingestion-service/src/pipeline.py

from typing import Dict, Any, List

from apps.ingestion_service.src.ontology_builder import ontology_builder

from packages.graph.neo4j_client import neo4j_client
from packages.embeddings.embedder import embedder
from packages.utils.helpers import generate_uuid


class IngestionPipeline:
    """
    End-to-end ingestion pipeline:
    text → ontology → embeddings → graph
    """

    def run(self, text: str) -> Dict[str, Any]:
        if not text:
            return {
                "status": "failed",
                "reason": "empty_text",
            }

        # --- Build ontology ---
        ontology = ontology_builder.build(text)

        entities = ontology.get("entities", [])
        relationships = ontology.get("relationships", [])

        # --- Embed entities ---
        entity_texts: List[str] = [e["name"] for e in entities if e.get("name")]
        embeddings: List[List[float]] = []

        if entity_texts:
            embeddings = embedder.embed_batch(entity_texts)

        # --- Write nodes ---
        for idx, entity in enumerate(entities):
            name = entity.get("name")
            if not name:
                continue

            node_id = generate_uuid()
            embedding = embeddings[idx] if idx < len(embeddings) else None

            query = """
            MERGE (n:Entity {name: $name})
            ON CREATE SET n.id = $id, n.embedding = $embedding
            RETURN n
            """

            neo4j_client.run_write(
                query,
                {
                    "name": name,
                    "id": node_id,
                    "embedding": embedding,
                },
            )

        # --- Write relationships ---
        for rel in relationships:
            source = rel.get("source")
            target = rel.get("target")
            rel_type = rel.get("type")

            if not source or not target or not rel_type:
                continue

            query = f"""
            MATCH (a:Entity {{name: $source}})
            MATCH (b:Entity {{name: $target}})
            MERGE (a)-[r:{rel_type}]->(b)
            RETURN r
            """

            neo4j_client.run_write(
                query,
                {
                    "source": source,
                    "target": target,
                },
            )

        return {
            "status": "success",
            "entities": len(entities),
            "relationships": len(relationships),
        }


# Singleton
ingestion_pipeline = IngestionPipeline()
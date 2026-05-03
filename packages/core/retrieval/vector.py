# packages/core/retrieval/vector.py

from typing import List, Dict, Any

from packages.embeddings.embedder import embedder
from packages.embeddings.similarity import cosine_similarity
from packages.graph.neo4j_client import neo4j_client


class VectorRetriever:
    """
    Performs semantic vector search using embeddings.
    Assumes embeddings are stored on nodes as `embedding` property.
    """

    def search(
        self,
        query: str,
        top_k: int = 10,
    ) -> List[Dict[str, Any]]:
        if not query:
            return []

        query_embedding = embedder.embed(query)

        # Fetch candidate nodes with embeddings
        cypher = """
        MATCH (n)
        WHERE exists(n.embedding)
        RETURN n
        LIMIT 100
        """

        records = neo4j_client.run_query(cypher)

        scored = []

        for record in records:
            node = record.get("n")
            if not node:
                continue

            embedding = node.get("embedding")
            if not embedding:
                continue

            score = cosine_similarity(query_embedding, embedding)

            scored.append(
                {
                    "node": node,
                    "score": score,
                    "type": "vector",
                }
            )

        scored.sort(key=lambda x: x["score"], reverse=True)

        return scored[:top_k]


vector_retriever = VectorRetriever()
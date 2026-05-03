# apps/ingestion-service/src/ontology_builder.py

from typing import Dict, Any, List

from apps.ingestion_service.src.chunker import chunker
from apps.ingestion_service.src.extractor import extractor
from apps.ingestion_service.src.resolver import resolver
from apps.ingestion_service.src.deduplicator import deduplicator


class OntologyBuilder:
    """
    End-to-end pipeline for building ontology from raw text.
    """

    def build(self, text: str) -> Dict[str, Any]:
        # Step 1: Chunk
        chunks = chunker.chunk(text)

        # Step 2: Extract ontology from each chunk
        extracted: List[Dict[str, Any]] = []
        for chunk in chunks:
            extracted.append(extractor.extract(chunk))

        # Step 3: Resolve entities across chunks
        resolved = resolver.resolve(extracted)

        # Step 4: Deduplicate
        final = deduplicator.deduplicate(resolved)

        return final


# Singleton
ontology_builder = OntologyBuilder()
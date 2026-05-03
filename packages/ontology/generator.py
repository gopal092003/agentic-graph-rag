# packages/ontology/generator.py

from typing import Dict, Any

from packages.llm.client import llm_client
from packages.llm.parser import extract_text, safe_parse_json


class OntologyGenerator:
    """
    Generates ontology (entities + relationships) from text using LLM.
    """

    def generate(self, text: str) -> Dict[str, Any]:
        if not text:
            return {"entities": [], "relationships": []}

        prompt = [
            {
                "role": "system",
                "content": "You are an ontology generator. Return JSON only.",
            },
            {
                "role": "user",
                "content": f"Extract ontology from text:\n{text}",
            },
        ]

        response = llm_client.chat(prompt)
        output = extract_text(response)

        ontology = safe_parse_json(
            output,
            default={"entities": [], "relationships": []},
        )

        return ontology


# Singleton
ontology_generator = OntologyGenerator()
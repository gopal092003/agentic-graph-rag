# packages/core/query/parser.py

from typing import Dict, Any, List

from packages.llm.client import llm_client
from packages.llm.parser import extract_text, safe_parse_json
from packages.utils.helpers import remove_none_values


class QueryParser:
    """
    Parses raw user query into structured representation.
    """

    def parse(self, query: str) -> Dict[str, Any]:
        """
        Extract structured components from query.
        """
        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        prompt = [
            {"role": "system", "content": "Extract structured query information."},
            {
                "role": "user",
                "content": f"""
Parse the following query into JSON with fields:
- entities (list of strings)
- keywords (list of strings)
- filters (object, optional)

Query: {query}

Return ONLY JSON.
""",
            },
        ]

        response = llm_client.chat(prompt)
        text = extract_text(response)

        data = safe_parse_json(text, default={})

        return {
            "original": query,
            "entities": data.get("entities", []),
            "keywords": data.get("keywords", []),
            "filters": remove_none_values(data.get("filters", {})),
        }


query_parser = QueryParser()
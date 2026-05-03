# packages/llm/parser.py

import json
import re
from typing import Any, Dict, List, Optional


class LLMParserError(Exception):
    """Raised when parsing LLM output fails."""
    pass


def extract_json(text: str) -> Dict[str, Any]:
    """
    Extract first valid JSON object from LLM output.
    Handles cases where LLM wraps JSON in text or code blocks.
    """
    if not text:
        raise LLMParserError("Empty response")

    # Remove markdown code fences if present
    cleaned = re.sub(r"```(json)?", "", text).strip()

    # Try direct parse first
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Fallback: find JSON substring
    match = re.search(r"\{.*\}", cleaned, re.DOTALL)
    if not match:
        raise LLMParserError("No JSON object found in response")

    json_str = match.group(0)

    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        raise LLMParserError(f"Invalid JSON: {e}")


def extract_list(text: str) -> List[Any]:
    """
    Extract JSON list from LLM output.
    """
    if not text:
        return []

    cleaned = re.sub(r"```(json)?", "", text).strip()

    try:
        data = json.loads(cleaned)
        if isinstance(data, list):
            return data
    except json.JSONDecodeError:
        pass

    match = re.search(r"\[.*\]", cleaned, re.DOTALL)
    if not match:
        return []

    try:
        data = json.loads(match.group(0))
        if isinstance(data, list):
            return data
    except json.JSONDecodeError:
        return []

    return []


def extract_text(response: Any) -> str:
    """
    Extract text content from OpenAI response object.
    Compatible with chat.completions response.
    """
    try:
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise LLMParserError(f"Failed to extract text: {e}")


def safe_parse_json(text: str, default: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Safe JSON parsing with fallback.
    """
    try:
        return extract_json(text)
    except LLMParserError:
        return default or {}


def validate_keys(data: Dict[str, Any], required_keys: List[str]) -> None:
    """
    Ensure required keys exist in parsed output.
    """
    missing = [k for k in required_keys if k not in data]
    if missing:
        raise LLMParserError(f"Missing required keys: {missing}")
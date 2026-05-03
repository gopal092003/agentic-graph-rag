# packages/utils/helpers.py

import uuid
import time
import hashlib
from typing import Any, Dict, List, Optional


def generate_uuid() -> str:
    """Generate a random UUID4 string."""
    return str(uuid.uuid4())


def get_timestamp_ms() -> int:
    """Get current timestamp in milliseconds."""
    return int(time.time() * 1000)


def hash_text(text: str) -> str:
    """Create a deterministic hash of text (used for deduplication/cache keys)."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def chunk_list(items: List[Any], chunk_size: int) -> List[List[Any]]:
    """Split a list into chunks."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be > 0")

    return [items[i : i + chunk_size] for i in range(0, len(items), chunk_size)]


def flatten_list(nested: List[List[Any]]) -> List[Any]:
    """Flatten a nested list."""
    return [item for sublist in nested for item in sublist]


def safe_get(d: Dict[str, Any], key: str, default: Optional[Any] = None) -> Any:
    """Safely get value from dict."""
    if not isinstance(d, dict):
        return default
    return d.get(key, default)


def merge_dicts(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
    """Shallow merge two dictionaries."""
    result = a.copy()
    result.update(b)
    return result


def remove_none_values(d: Dict[str, Any]) -> Dict[str, Any]:
    """Remove keys with None values."""
    return {k: v for k, v in d.items() if v is not None}


def ensure_list(value: Any) -> List[Any]:
    """Ensure the value is a list."""
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]
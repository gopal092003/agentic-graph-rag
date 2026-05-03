# packages/embeddings/similarity.py

from typing import List
import math


def dot_product(a: List[float], b: List[float]) -> float:
    """
    Compute dot product between two vectors.
    """
    if len(a) != len(b):
        raise ValueError("Vectors must be of same length")

    return sum(x * y for x, y in zip(a, b))


def l2_norm(v: List[float]) -> float:
    """
    Compute L2 norm (magnitude) of a vector.
    """
    return math.sqrt(sum(x * x for x in v))


def cosine_similarity(a: List[float], b: List[float]) -> float:
    """
    Compute cosine similarity between two vectors.
    """
    if len(a) != len(b):
        raise ValueError("Vectors must be of same length")

    norm_a = l2_norm(a)
    norm_b = l2_norm(b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product(a, b) / (norm_a * norm_b)


def normalize_vector(v: List[float]) -> List[float]:
    """
    Normalize a vector to unit length.
    """
    norm = l2_norm(v)
    if norm == 0:
        return v
    return [x / norm for x in v]
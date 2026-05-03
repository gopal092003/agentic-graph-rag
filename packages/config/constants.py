# packages/config/constants.py

"""
Central constants used across the platform.
Avoid putting environment-specific values here.
"""

# --- Retrieval Types ---
RETRIEVAL_VECTOR = "vector"
RETRIEVAL_GRAPH = "graph"
RETRIEVAL_FILTER = "filter"
RETRIEVAL_HYBRID = "hybrid"

RETRIEVAL_TYPES = {
    RETRIEVAL_VECTOR,
    RETRIEVAL_GRAPH,
    RETRIEVAL_FILTER,
    RETRIEVAL_HYBRID,
}

# --- Agent Roles ---
AGENT_PLANNER = "planner"
AGENT_EXECUTOR = "executor"
AGENT_REFLECTOR = "reflector"

# --- Query Types ---
QUERY_SIMPLE = "simple"
QUERY_COMPLEX = "complex"
QUERY_MULTI_HOP = "multi_hop"
QUERY_FILTER = "filter"

# --- Graph Defaults ---
DEFAULT_NODE_LABEL = "Entity"
DEFAULT_RELATIONSHIP_TYPE = "RELATED_TO"

# --- Ontology ---
ONTOLOGY_VERSION_PREFIX = "v"
ONTOLOGY_MAX_DEPTH = 5

# --- Embeddings ---
SIMILARITY_COSINE = "cosine"
SIMILARITY_DOT = "dot"

# --- Ranking ---
FUSION_RRF = "reciprocal_rank_fusion"
DEFAULT_RERANK_TOP_K = 20

# --- Cache ---
CACHE_NAMESPACE_QUERY = "query"
CACHE_TTL_SECONDS = 300

# --- Streaming ---
STREAM_EVENT_START = "start"
STREAM_EVENT_TOKEN = "token"
STREAM_EVENT_END = "end"
STREAM_EVENT_ERROR = "error"

# --- Worker Jobs ---
JOB_TYPE_INGESTION = "ingestion"
JOB_TYPE_EMBEDDING = "embedding"

# --- Error Codes ---
ERROR_TIMEOUT = "timeout"
ERROR_VALIDATION = "validation_error"
ERROR_NOT_FOUND = "not_found"
ERROR_INTERNAL = "internal_error"
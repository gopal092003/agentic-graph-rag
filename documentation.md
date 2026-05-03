# documentation.md

## Overview

Agentic Graph RAG is a production-grade platform that combines:

* Knowledge Graphs (Neo4j Aura)
* Vector Search (OpenAI embeddings)
* Agentic Reasoning (LLM-driven planning + execution)

The system enables natural language queries over structured + unstructured data with hybrid retrieval.

---

## Architecture

### 1. Ingestion Layer

Responsible for transforming raw text into structured knowledge.

Pipeline:

```
Text → Chunking → Extraction → Resolution → Deduplication → Ontology → Graph + Embeddings
```

Key modules:

* `chunker.py`
* `extractor.py`
* `resolver.py`
* `deduplicator.py`
* `ontology_builder.py`
* `pipeline.py`

---

### 2. Core Platform (packages/)

#### Agents

* Planner → generates execution steps
* Executor → runs retrieval tools
* Reflector → evaluates results
* Memory → stores reasoning
* Budget → controls execution cost
* Guardrails → ensures safety

#### Retrieval

* Vector search (embeddings)
* Graph traversal (Neo4j)
* Filter queries (Cypher constraints)
* Hybrid retrieval

#### Orchestrator

Controls full flow:

```
Query → Parse → Normalize → Intent → Decompose → Plan → Execute → Rank → Reflect
```

---

### 3. API Layer (FastAPI)

Endpoints:

* `/query`
* `/ontology/generate`
* `/ontology/update`
* `/ingest`
* `/health`

---

### 4. Worker Layer

Handles async jobs:

* ingestion jobs
* embedding jobs

Queue:

* Redis-backed

---

### 5. Frontend (Next.js)

Features:

* Query UI
* Graph visualization
* Ontology editor
* Streaming responses

---

## Agentic Flow

```
User Query
   ↓
Query Parser
   ↓
Intent Detection
   ↓
Router (fast decision)
   ↓
Planner (LLM)
   ↓
Executor
   ↓
Retrieval (vector / graph / filter)
   ↓
Ranking
   ↓
Reflection (confidence)
   ↓
Response
```

---

## Retrieval Strategy

| Query Type | Strategy |
| ---------- | -------- |
| Simple     | Vector   |
| Filter     | Filter   |
| Multi-hop  | Graph    |
| Complex    | Hybrid   |

---

## Ontology System

Features:

* LLM-generated schema
* Versioning
* Evolution tracking
* Migration support

---

## Observability

* Logging
* Tracing (optional)
* Metrics collection

---

## Caching

* Query-level caching (Redis)
* Reduces repeated computation

---

## Deployment

### Services

* API (FastAPI)
* Worker
* Ingestion service
* Redis

### Infra

* Docker Compose (local)
* Terraform (AWS skeleton)
* Vercel (frontend)

---

## Testing

* Unit tests (agents, retrieval, graph)
* Integration tests (pipeline)

---

## Key Design Principles

* Modular architecture
* Separation of concerns
* Agent-driven orchestration
* Hybrid retrieval
* Extensibility

---

## Limitations (Current)

* Vector search is naive (no ANN index)
* Graph queries are basic
* No persistent feedback learning
* No distributed tracing backend

---

## Future Improvements

* Add FAISS / PGVector
* Improve Cypher generation
* Add multi-agent collaboration
* Add real-time streaming reasoning
* Add RBAC / multi-tenant isolation
* Add evaluation dashboards

---

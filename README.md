# Agentic Graph RAG

A production-oriented Retrieval-Augmented Generation (RAG) platform that combines knowledge graphs, vector search, and agentic reasoning to answer complex queries over unstructured data. The system integrates Neo4j for graph storage, vector embeddings for semantic retrieval, and LLM-powered agents for query planning and multi-step reasoning.

---

## Overview

Traditional RAG systems rely solely on vector similarity, which can struggle with multi-hop reasoning and relationship-aware queries. This project extends the RAG workflow by combining semantic search with a knowledge graph, enabling the system to reason over entities and their relationships before generating responses.

The platform follows a modular architecture with dedicated services for ingestion, retrieval, graph management, and agent orchestration, making it suitable for experimentation and production deployment.

---

## Features

- Automatic ontology generation from unstructured documents
- Knowledge graph construction with entity resolution
- Hybrid retrieval using vector search and graph traversal
- Agent-based query planning and execution
- Multi-step reasoning with reflection
- Streaming responses
- Interactive graph exploration
- Visual ontology editor
- Modular service-oriented architecture

---

## System Architecture

The platform consists of independent services responsible for ingestion, retrieval, graph management, and API orchestration.

<p align="center">
  <img src="docs/images/system-architecture.png" alt="System Architecture" width="900"/>
</p>

---

## Query Execution

User queries pass through several stages before a response is generated.

<p align="center">
  <img src="docs/images/query-flow.png" alt="Query Flow" width="900"/>
</p>

The workflow consists of:

1. Parse the user query.
2. Plan retrieval using an LLM agent.
3. Execute graph and vector retrieval.
4. Rank and combine retrieved context.
5. Perform reflection when necessary.
6. Generate the final response.

---

## Knowledge Graph

The system automatically extracts entities and relationships from documents to construct a knowledge graph.

<p align="center">
  <img src="docs/images/graph-example.png" alt="Knowledge Graph Example" width="900"/>
</p>

---

## Ontology Generation

Entity types and relationships are generated automatically using an LLM during document ingestion.

<p align="center">
  <img src="docs/images/ontology-diagram.png" alt="Ontology Diagram" width="900"/>
</p>

---

## Ingestion Pipeline

The ingestion pipeline transforms raw documents into graph and vector representations.

<p align="center">
  <img src="docs/images/ingestion-pipeline.png" alt="Ingestion Pipeline" width="900"/>
</p>

The pipeline includes:

- Document chunking
- Entity extraction
- Entity resolution
- Deduplication
- Ontology construction
- Graph storage
- Embedding generation

---

## Technology Stack

### Backend

- Python
- FastAPI
- Neo4j Aura
- Redis
- OpenAI API

### Frontend

- Next.js (App Router)
- TypeScript

### Infrastructure

- Docker
- Terraform
- Vercel

---

## Project Structure

```
apps/
├── api-service/
├── ingestion-service/
├── web/
└── worker/

packages/
├── cache/
├── core/
├── embeddings/
├── graph/
├── llm/
├── observability/
└── ontology/

infra/
scripts/
tests/
```

---

## Installation

Clone the repository:

```
git clone https://github.com/gopal092003/agentic-graph-rag.git

cd agentic-graph-rag
```

---

## Configuration

Copy the environment template:

```
cp .env.example .env
```

Configure the required variables:

```env
OPENAI_API_KEY=

NEO4J_URI=

NEO4J_USERNAME=

NEO4J_PASSWORD=
```

---

## Running the Backend

```
cd infra/docker

docker-compose up --build
```

---

## Running the Frontend

```
cd apps/web

npm install

npm run dev
```

---

## API Examples

### Query

```http
POST /api/query
```

```json
{
  "query": "Who works for CompanyX?"
}
```

### Generate Ontology

```http
POST /api/ontology/generate
```

```json
{
  "text": "Alice works at CompanyX."
}
```

### Ingest Documents

```http
POST /api/ingest
```

```json
{
  "text": "Your document here."
}
```

---

## Testing

Run the test suite:

```
pytest
```

Example scripts:

```
python scripts/seed_graph.py

python scripts/test_query.py
```

---

## Future Improvements

- Additional vector database support (FAISS, Qdrant)
- Improved Cypher generation and validation
- Multi-agent collaboration
- Streaming reasoning
- User feedback integration
- Multi-tenant architecture

---

## Author

**Gopal Gupta**

GitHub: https://github.com/gopal092003

---

## License

This project is licensed under the MIT License.

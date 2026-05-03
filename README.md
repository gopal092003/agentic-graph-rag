# Agentic Graph RAG

An extensible, production-grade platform for building intelligent retrieval systems that combine:

* Knowledge Graphs (Neo4j)
* Vector Search (OpenAI embeddings)
* Agentic AI reasoning

---

## 🚀 Repository

🔗 GitHub: https://github.com/gopal092003/agentic-graph-rag
👤 Author: Gopal Gupta (https://github.com/gopal092003)

---

## ✨ Features

* Automatic ontology generation from unstructured text
* Knowledge graph construction with entity resolution
* Hybrid retrieval (vector + graph + filters)
* Agent-based query planning and execution
* Multi-step reasoning with reflection
* Streaming responses
* Visual ontology editor
* Graph exploration UI

---

## 🧠 System Architecture

![System Architecture](docs/images/system-architecture.png)

> Services (API, ingestion, worker), data stores (Neo4j, Redis), and interactions.

---

## 🔄 Query Execution Flow

![Query Flow](docs/images/query-flow.png)

> Query → Parse → Plan → Execute → Retrieve → Rank → Reflect → Response

---

## 🕸 Graph Visualization Example

![Graph Example](docs/images/graph-example.png)

> Example knowledge graph output with nodes and relationships.

---

## 🧩 Ontology / Schema Design

![Ontology Diagram](docs/images/ontology-diagram.png)

> Entities, relationships, and schema generated via LLM.

---

## ⚙️ Ingestion Pipeline

![Ingestion Pipeline](docs/images/ingestion-pipeline.png)

> Chunk → Extract → Resolve → Deduplicate → Build Ontology → Store

---

## 🏗 Tech Stack

### Backend

* Python
* FastAPI
* Neo4j Aura
* Redis
* OpenAI API

### Frontend

* Next.js (App Router)
* TypeScript

### Infrastructure

* Docker
* Terraform
* Vercel

---

## 📁 Project Structure

```bash
apps/
  web/
  api-service/
  ingestion-service/
  worker/

packages/
  core/
  graph/
  llm/
  embeddings/
  ontology/
  cache/
  observability/

infra/
scripts/
tests/
```

---

## ⚙️ Setup

### 1. Clone Repository

```bash
git clone https://github.com/gopal092003/agentic-graph-rag.git
cd agentic-graph-rag
```

---

### 2. Configure Environment

```bash
cp .env.example .env
```

Update values:

* OPENAI_API_KEY
* NEO4J_URI
* NEO4J_USERNAME
* NEO4J_PASSWORD

---

### 3. Run Backend (Docker)

```bash
cd infra/docker
docker-compose up --build
```

---

### 4. Run Frontend

```bash
cd apps/web
npm install
npm run dev
```

---

## 🧪 Usage

### Query API

```json
POST /api/query
{
  "query": "Who works for CompanyX?"
}
```

---

### Ontology Generation

```json
POST /api/ontology/generate
{
  "text": "Alice works at CompanyX"
}
```

---

### Ingestion

```json
POST /api/ingest
{
  "text": "Your document here"
}
```

---

## 🧩 Example

```bash
python scripts/seed_graph.py
python scripts/test_query.py
```

---

## 🧪 Testing

```bash
pytest
```

---

## 🧠 Architecture Highlights

* Agent-driven planning + execution loop
* Hybrid retrieval orchestration
* Multi-step reasoning with reflection
* Modular and extensible design

---

## 🚧 Future Improvements

* Add FAISS / vector index
* Improve Cypher generation + validation
* Multi-agent collaboration
* Real-time streaming reasoning
* Feedback-driven learning
* Multi-tenant isolation

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

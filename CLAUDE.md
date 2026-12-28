# vuln-graphrag: CLAUDE.md

## Project goal
A learning and portfolio project: GraphRAG over public vulnerability data (OSV / GitHub Advisory). First ecosystem: PyPI.
The goal is to learn RAG, Neo4j, Spark, Iceberg and LangGraph by building, and to prove each skill with code and metrics.

## Working rules for Claude Code
- I'm learning. Explain decisions, and don't write large amounts of code without explaining what it does and why.
- Small steps: every step ends with something that runs and is tested.
- Don't add libraries without justifying them. Prefer the stack defined below.
- Every quality improvement is measured against the golden set, before and after. No measurement, no improvement.
- Public data only (OSV). Don't touch any company's internal information.

## Stack
- Python 3.12, with uv for package management
- Postgres + pgvector (Docker Compose)
- Neo4j (Docker Compose, from week 2)
- Apache Spark + Apache Iceberg (from week 3)
- LangChain / LangGraph (agent, from week 4)
- RAGAS for evaluation, Langfuse for tracing (from week 5)
- FastAPI + MCP server (from week 5)

## Proposed repo structure
```
vuln-graphrag/
  README.md
  CLAUDE.md
  docker-compose.yml
  pyproject.toml
  src/
    ingest/      # OSV download, parsing, chunking, embeddings
    retrieval/   # vector search, hybrid search, reranking
    graph/       # Neo4j: schema, loading, Cypher
    agent/       # LangGraph
    eval/        # golden set, RAGAS
  data/          # not in git
  notebooks/     # exploration only
```

## Week 1: practical RAG
Day 1: repo + Docker pgvector + OSV PyPI download + first ingestion + one working vector search.
Days 2-3: hybrid search (BM25 + vector), RRF, reranking.
Day 4: golden set of 30 questions, measuring recall@k and faithfulness (RAGAS).
Day 5: one measurable improvement + documentation in the README.

## Example questions for the system
- Which packages are affected by a given CVE, and in which versions was it fixed?
- What is the dependency path from package X to vulnerability Y?
- Which critical PyPI vulnerabilities were published this month, and what do they have in common?

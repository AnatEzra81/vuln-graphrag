# vuln-graphrag

A GraphRAG system over public vulnerability data from [OSV](https://osv.dev), starting with the PyPI ecosystem.

The goal is to answer questions such as:

- Which packages are affected by a given CVE, and which versions fix it?
- What is the dependency path from package X to vulnerability Y?
- Which critical PyPI vulnerabilities were published this month, and what do they have in common?

## Status

The repository structure is in place. Nothing is ingested or searchable yet, and each folder below describes what it will hold.

## Setup

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python 3.12 if you don't have it.

```bash
git clone https://github.com/AnatEzra81/vuln-graphrag.git
cd vuln-graphrag
uv sync
uv run python -c "import ingest, retrieval, graph, agent, eval; print('Setup works')"
```

## Structure

| Path | Purpose |
| --- | --- |
| `src/ingest/` | Download OSV data, parse it, chunk it and create embeddings |
| `src/retrieval/` | Vector search, hybrid search and reranking |
| `src/graph/` | Neo4j schema, loading and Cypher queries |
| `src/agent/` | LangGraph agent |
| `src/eval/` | Golden question set and quality metrics |
| `notebooks/` | Exploration only |
| `data/` | Downloaded data, not stored in git |

## Data

Only public OSV data is used.

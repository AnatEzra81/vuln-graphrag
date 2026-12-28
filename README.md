# vuln-graphrag

A GraphRAG system over public vulnerability data from [OSV](https://osv.dev), starting with the PyPI ecosystem.

The goal is to answer questions such as:

- Which packages are affected by a given CVE, and which versions fix it?
- What is the dependency path from package X to vulnerability Y?
- Which critical PyPI vulnerabilities were published this month, and what do they have in common?

## Status

The repository structure and the database are in place. Nothing is ingested or searchable yet, and each folder under `src/` describes what it will hold.

## Setup

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python 3.12 if you don't have it.

```bash
git clone https://github.com/AnatEzra81/vuln-graphrag.git
cd vuln-graphrag
uv sync
uv run python -c "import ingest, retrieval, graph, agent, eval; print('Setup works')"
```

### Database

Postgres with [pgvector](https://github.com/pgvector/pgvector) runs in Docker, so you also need [Docker](https://docs.docker.com/get-started/get-docker/) with Compose.

```bash
cp .env.example .env    # then set your own password in .env
docker compose up -d --wait
uv run --env-file .env python scripts/check_db.py
```

The last command connects, turns on pgvector and compares a few small vectors. It ends with `Database check passed`.

`docker compose down` stops the database and keeps its data. `docker compose down -v` also deletes the data. The password is set when the data is first created, so changing it in `.env` later has no effect on an existing database.

If port 5432 is already in use, change `PGPORT` in `.env`.

## Structure

| Path | Purpose |
| --- | --- |
| `src/ingest/` | Download OSV data, parse it, chunk it and create embeddings |
| `src/retrieval/` | Vector search, hybrid search and reranking |
| `src/graph/` | Neo4j schema, loading and Cypher queries |
| `src/agent/` | LangGraph agent |
| `src/eval/` | Golden question set and quality metrics |
| `scripts/` | Small command-line checks |
| `notebooks/` | Exploration only |
| `data/` | Downloaded data, not stored in git |

## Data

Only public OSV data is used.

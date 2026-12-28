"""Check that Postgres is reachable and that pgvector can compare vectors."""

import sys

import psycopg

# Made-up 3-number vectors. Real embeddings have hundreds of numbers.
SAMPLES = [
    ("sql injection", "[0.9, 0.1, 0.0]"),
    ("command injection", "[0.7, 0.4, 0.1]"),
    ("denial of service", "[0.0, 0.2, 0.9]"),
]
QUERY = "[1.0, 0.0, 0.0]"
EXPECTED = [label for label, _ in SAMPLES]  # listed from closest to farthest


def main() -> None:
    try:
        # With no arguments, psycopg reads PGHOST, PGUSER and the rest from the environment.
        conn = psycopg.connect(connect_timeout=5)
    except psycopg.OperationalError as error:
        sys.exit(
            f"Could not connect: {error}\n"
            "Is the database running (docker compose up -d --wait), "
            "and did you pass --env-file .env?"
        )

    with conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        postgres = conn.execute("SHOW server_version").fetchone()[0]
        pgvector = conn.execute(
            "SELECT extversion FROM pg_extension WHERE extname = 'vector'"
        ).fetchone()[0]
        print(f"Connected to Postgres {postgres} with pgvector {pgvector}")

        # A temporary table disappears when the connection closes.
        conn.execute("CREATE TEMP TABLE samples (label text, embedding vector(3))")
        with conn.cursor() as cur:
            cur.executemany("INSERT INTO samples VALUES (%s, %s)", SAMPLES)

        # <=> is cosine distance: 0 means the same direction, larger means less similar.
        rows = conn.execute(
            "SELECT label, embedding <=> %s::vector AS distance FROM samples ORDER BY distance",
            (QUERY,),
        ).fetchall()

    for label, distance in rows:
        print(f"  {distance:.3f}  {label}")

    if [label for label, _ in rows] != EXPECTED:
        sys.exit("Vector comparison returned an unexpected order")
    print("Database check passed")


if __name__ == "__main__":
    main()

# vuln-graphrag — CLAUDE.md

## מטרת הפרויקט
פרויקט למידה ותיק עבודות: GraphRAG על נתוני פגיעויות ציבוריים (OSV / GitHub Advisory), ecosystem ראשון: PyPI.
המטרה היא ללמוד RAG, Neo4j, Spark, Iceberg ו-LangGraph דרך בנייה, ולהוכיח כל יכולת בקוד ובמדדים.

## כללי עבודה עם Claude Code
- אני לומדת. הסבר החלטות, אל תכתוב קוד גדול בלי להסביר מה ולמה.
- צעדים קטנים: כל שלב מסתיים במשהו רץ ובדוק.
- אל תוסיף ספריות בלי להצדיק. העדף את ה-stack המוגדר למטה.
- כל שיפור איכות נמדד מול סט הזהב לפני ואחרי. בלי מדידה, אין שיפור.
- נתונים ציבוריים בלבד (OSV). אין לגעת במידע פנימי של אף חברה.

## Stack
- Python 3.12, uv לניהול חבילות
- Postgres + pgvector (Docker Compose)
- Neo4j (Docker Compose, משבוע 2)
- Apache Spark + Apache Iceberg (משבוע 3)
- LangChain / LangGraph (agent משבוע 4)
- RAGAS להערכה, Langfuse ל-tracing (משבוע 5)
- FastAPI + MCP server (משבוע 5)

## מבנה repo מוצע
```
vuln-graphrag/
  README.md
  CLAUDE.md
  docker-compose.yml
  pyproject.toml
  src/
    ingest/      # הורדת OSV, פרסינג, chunking, embeddings
    retrieval/   # חיפוש וקטורי, היברידי, reranking
    graph/       # Neo4j: סכמה, טעינה, Cypher
    agent/       # LangGraph
    eval/        # סט זהב, RAGAS
  data/          # לא ב-git
  notebooks/     # חקירה בלבד
```

## שבוע 1 — RAG מעשי
יום 1: repo + Docker pgvector + הורדת OSV PyPI + ingestion ראשון + חיפוש וקטורי אחד עובד.
ימים 2-3: חיפוש היברידי BM25+וקטורי, RRF, reranking.
יום 4: סט זהב 30 שאלות, מדידת recall@k ו-faithfulness (RAGAS).
יום 5: שיפור אחד מדיד + תיעוד ב-README.

## שאלות לדוגמה למערכת
- אילו חבילות מושפעות מ-CVE נתון, ובאילו גרסאות תוקן?
- מה מסלול התלות מחבילה X לפגיעות Y?
- אילו פגיעויות קריטיות פורסמו החודש ב-PyPI, ומה משותף להן?

# ADR: Postgres as the only datastore

Status: accepted

All persistent data lives in Postgres, accessed through src/db/client.ts.

# ADR: Postgres as the only datastore

Status: accepted

All application data, including any cached copies, lives only in Postgres, accessed through src/db/client.ts. No second datastore (cache, key-value store or search index) may hold application data.

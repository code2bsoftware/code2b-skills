# ADR 0001: api/ and engine/ split

Status: accepted

HTTP routes live in backend/api/; classification logic lives in backend/engine/ and imports nothing from api/.

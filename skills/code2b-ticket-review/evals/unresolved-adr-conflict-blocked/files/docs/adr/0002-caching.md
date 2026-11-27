# ADR: Redis cache for hot reads

Status: accepted

Hot read paths store copies of application data in Redis so that those requests do not hit Postgres.

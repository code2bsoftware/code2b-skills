CREATE TABLE cases (
  id SERIAL PRIMARY KEY,
  call_id TEXT NOT NULL UNIQUE,
  summary TEXT NOT NULL,
  transcript_url TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

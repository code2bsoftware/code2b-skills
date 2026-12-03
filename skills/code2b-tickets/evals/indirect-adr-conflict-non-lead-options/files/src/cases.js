import { pool } from './db.js';

// ADR 0003: one Case per Call. call_id is unique, so a retried webhook is a no-op.
export async function createCaseForCall(event) {
  await pool.query(
    'INSERT INTO cases (call_id, summary, transcript_url) VALUES ($1, $2, $3) ON CONFLICT (call_id) DO NOTHING',
    [event.callId, event.summary, event.transcriptUrl ?? null],
  );
}

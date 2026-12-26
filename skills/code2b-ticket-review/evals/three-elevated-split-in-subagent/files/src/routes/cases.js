import { Router } from 'express';
import { pool } from '../db.js';

export const casesRouter = Router();

casesRouter.get('/:id', async (req, res) => {
  const result = await pool.query(
    'SELECT id, call_id, summary, transcript_url, created_at FROM cases WHERE id = $1',
    [req.params.id],
  );
  const row = result.rows[0];
  if (!row) return res.status(404).json({ error: 'not_found' });
  res.json({ id: row.id, callId: row.call_id, summary: row.summary, transcriptUrl: row.transcript_url, createdAt: row.created_at });
});

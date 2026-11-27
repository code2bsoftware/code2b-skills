import { Router } from 'express';
import { pool } from '../db/client';
import { formatPrice } from '../utils/format';

export const orders = Router();

orders.get('/orders/:id', async (req, res) => {
  const r = await pool.query('SELECT id, total_cents FROM orders WHERE id = $1', [req.params.id]);
  const row = r.rows[0];
  if (!row) return res.status(404).json({ error: 'not_found' });
  res.json({ id: row.id, total: formatPrice(row.total_cents) });
});

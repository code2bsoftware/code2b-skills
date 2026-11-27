import { Router } from 'express';
import { pool } from '../db/client';
import { formatPrice } from '../utils/format';

export const orders = Router();

orders.get('/orders/:id', async (req, res) => {
  const r = await pool.query('SELECT id, total_cents FROM orders WHERE id = $1', [req.params.id]);
  const row = r.rows[0];
  res.json({ order_id: row.id, total_display: formatPrice(row.total_cents) });
});

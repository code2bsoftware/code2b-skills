import { Router } from 'express';
import { pool } from '../db.js';
import { formatPrice } from '../money.js';

export const ordersRouter = Router();

ordersRouter.get('/:id', async (req, res) => {
  const result = await pool.query('SELECT id, total_cents, status FROM orders WHERE id = $1', [req.params.id]);
  const order = result.rows[0];
  if (!order) return res.status(404).json({ error: 'not_found' });
  res.json({ id: order.id, total: formatPrice(order.total_cents), status: order.status });
});

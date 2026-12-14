import { Router } from 'express';
import { pool } from '../db.js';
import { formatPrice } from '../money.js';

export const refundsRouter = Router();

refundsRouter.post('/:id/refunds', async (req, res) => {
  const cents = Number(req.body.amount_cents);
  if (!Number.isInteger(cents) || cents <= 0) return res.status(400).json({ error: 'invalid_amount' });
  await pool.query('INSERT INTO refunds (order_id, amount_cents) VALUES ($1, $2)', [req.params.id, cents]);
  res.status(201).json({ refunded: formatPrice(cents) });
});

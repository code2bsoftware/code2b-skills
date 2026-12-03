import { pool } from './db.js';

// Called by the payment provider's webhook handler once a payment is captured.
export async function markPaid(orderId) {
  const result = await pool.query(
    "UPDATE orders SET status = 'paid' WHERE id = $1 AND status = 'open' RETURNING id, total_cents, status, customer_email",
    [orderId],
  );
  return result.rows[0] ?? null;
}

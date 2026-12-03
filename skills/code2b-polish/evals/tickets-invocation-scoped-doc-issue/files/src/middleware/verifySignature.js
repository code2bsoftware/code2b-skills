import crypto from 'node:crypto';
import { config } from '../config.js';

// ADR 0002: runs before any other webhook processing. req.body is the raw Buffer.
export function verifySignature(req, res, next) {
  const expected = crypto.createHmac('sha256', config.webhookSecret).update(req.body).digest('hex');
  const given = req.get('X-Signature') ?? '';
  const ok = given.length === expected.length && crypto.timingSafeEqual(Buffer.from(given), Buffer.from(expected));
  if (!ok) return res.status(401).json({ error: 'invalid_signature' });
  next();
}

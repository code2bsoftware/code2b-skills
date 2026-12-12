import { test } from 'node:test';
import assert from 'node:assert/strict';
import { isExpired } from '../src/session.js';

test('isExpired is false inside the TTL', () => {
  const start = new Date('2026-01-01T10:00:00Z');
  assert.equal(isExpired(start, new Date('2026-01-01T10:10:00Z')), false);
});

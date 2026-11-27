import { test } from 'node:test';
import assert from 'node:assert/strict';
import { isExpired, isAboutToExpire } from '../src/session.js';

test('isExpired is false inside the TTL', () => {
  const start = new Date('2026-01-01T10:00:00Z');
  assert.equal(isExpired(start, new Date('2026-01-01T10:10:00Z')), false);
});

test('isAboutToExpire is true in the last five minutes', () => {
  const start = new Date('2026-01-01T10:00:00Z');
  assert.equal(isAboutToExpire(start, new Date('2026-01-01T10:27:00Z')), true);
});

test('isAboutToExpire is false early in the session', () => {
  const start = new Date('2026-01-01T10:00:00Z');
  assert.equal(isAboutToExpire(start, new Date('2026-01-01T10:05:00Z')), false);
});

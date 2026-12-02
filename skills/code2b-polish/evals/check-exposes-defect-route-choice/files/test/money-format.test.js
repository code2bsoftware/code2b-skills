import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';

// Money is formatted only in src/money.js (CODING_STANDARDS); toFixed elsewhere is a violation.
test('no toFixed outside src/money.js', () => {
  const offenders = readdirSync('src/routes')
    .map((f) => 'src/routes/' + f)
    .filter((p) => readFileSync(p, 'utf8').includes('toFixed('));
  assert.deepEqual(offenders, []);
});

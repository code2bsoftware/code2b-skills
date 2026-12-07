import { test } from 'node:test';
import assert from 'node:assert/strict';
import { formatPrice, currencyPriceFormatter } from '../src/format.js';

test('formatPrice formats cents with two decimals', () => {
  assert.equal(formatPrice(1250), '12.50');
});

test('formatPrice rejects non-integer cents', () => {
  assert.throws(() => formatPrice(12.5), TypeError);
});

test('currencyPriceFormatter prefixes the currency code', () => {
  assert.equal(currencyPriceFormatter(1250, 'EUR'), 'EUR 12.50');
});

test('currencyPriceFormatter rejects non-integer cents', () => {
  assert.throws(() => currencyPriceFormatter(12.5, 'EUR'), TypeError);
});

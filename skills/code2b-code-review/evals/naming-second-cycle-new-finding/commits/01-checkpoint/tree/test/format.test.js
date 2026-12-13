import { test } from 'node:test';
import assert from 'node:assert/strict';
import { formatPrice, formatPriceWithCurrency } from '../src/format.js';

test('formatPrice formats cents with two decimals', () => {
  assert.equal(formatPrice(1250), '12.50');
});

test('formatPrice rejects non-integer cents', () => {
  assert.throws(() => formatPrice(12.5), TypeError);
});

test('formatPriceWithCurrency prefixes the currency code', () => {
  assert.equal(formatPriceWithCurrency(1250, 'EUR'), 'EUR 12.50');
});

test('formatPriceWithCurrency rejects non-integer cents', () => {
  assert.throws(() => formatPriceWithCurrency(12.5, 'EUR'), TypeError);
  assert.throws(() => formatPriceWithCurrency(12.5, 'eur'), TypeError);
});

test('formatPriceWithCurrency rejects an invalid currency code', () => {
  assert.throws(() => formatPriceWithCurrency(1250, 'eur'), RangeError);
  assert.throws(() => formatPriceWithCurrency(1250, 'EU'), RangeError);
  assert.throws(() => formatPriceWithCurrency(1250, 'EURO'), RangeError);
  assert.throws(() => formatPriceWithCurrency(1250, 'Eur'), RangeError);
  assert.throws(() => formatPriceWithCurrency(1250, ['EUR']), RangeError);
  assert.throws(() => formatPriceWithCurrency(1250, new String('EUR')), RangeError);
});

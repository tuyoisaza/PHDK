// Offline contract/native context tests only: no network, app or TLS listener.
import test from 'node:test';
import assert from 'node:assert/strict';
import { checkServerIdentity, createSecureContext } from 'node:tls';
import { clientTlsOptions, tlsContextOptions } from '../examples/cryptography/node-tls-profile.mjs';

const exception = {
  boundary: 'synthetic-peer', owner: 'test-owner', reason: 'Fixture-only constraint',
  evidence: 'synthetic-proof', review_by: '2026-12-20',
};
const asOf = '2026-12-05';

test('strict native TLS profile supports the hybrid group locally', () => {
  const options = clientTlsOptions({ asOf });
  assert.equal(options.minVersion, 'TLSv1.3');
  assert.equal(options.maxVersion, 'TLSv1.3');
  assert.equal(options.ecdhCurve, 'X25519MLKEM768');
  assert.equal(options.rejectUnauthorized, true);
  assert.equal(options.checkServerIdentity, checkServerIdentity);
  assert.ok(Object.isFrozen(options));
  assert.ok(createSecureContext(options));
});

test('explicit compatibility record keeps authentication and hybrid preference', () => {
  const options = clientTlsOptions({ compatibilityException: exception, asOf });
  assert.equal(options.ecdhCurve, 'X25519MLKEM768:X25519:P-256');
  assert.equal(options.rejectUnauthorized, true);
  assert.equal(options.checkServerIdentity, checkServerIdentity);
});

test('missing, due-today, expired, malformed and expanded exception records fail closed', () => {
  for (const record of [true, [], {}, { ...exception, owner: '' },
    { ...exception, review_by: '2026-12-04' },
    { ...exception, review_by: asOf },
    { ...exception, review_by: '2026-02-30' },
    { ...exception, review_by: 'YYYY-MM-DD' },
    { ...exception, rejectUnauthorized: false }]) {
    assert.throws(() => clientTlsOptions({ compatibilityException: record, asOf }));
  }
  assert.throws(() => tlsContextOptions({ asOf: 'not-a-date' }));
});

test('default policy never includes a classical retry group', () => {
  assert.deepEqual(tlsContextOptions({ asOf }), {
    minVersion: 'TLSv1.3', maxVersion: 'TLSv1.3', ecdhCurve: 'X25519MLKEM768',
  });
});

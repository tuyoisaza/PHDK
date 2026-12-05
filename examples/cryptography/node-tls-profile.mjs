// Native Node TLS reference. Pure configuration/context construction; no sockets.
// Apply only to a peer assessed under PHDK_CRYPTOGRAPHY_STANDARD.md.
import { checkServerIdentity, createSecureContext } from 'node:tls';

export const HYBRID_GROUP = 'X25519MLKEM768';

function isoDay(value) {
  if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(value)) {
    throw new TypeError('Expected an ISO date (YYYY-MM-DD)');
  }
  const parsed = new Date(`${value}T00:00:00Z`);
  if (!Number.isFinite(parsed.getTime()) || parsed.toISOString().slice(0, 10) !== value) {
    throw new TypeError('Invalid calendar date');
  }
  return value;
}

/**
 * Strict hybrid-only TLS by default. A reviewed, per-peer exception can permit
 * classical groups. The exception record is evidence, not a permission grant.
 * asOf is a deterministic-test input; operational calls use the current date.
 * review_by is exclusive: the record has expired when that UTC date starts.
 * Validation happens at construction; consumers must revalidate before new
 * connections and retire affected pools/sessions before the exception expires.
 */
export function tlsContextOptions({ compatibilityException = null, asOf } = {}) {
  const today = isoDay(asOf ?? new Date().toISOString().slice(0, 10));
  let groups = HYBRID_GROUP;
  if (compatibilityException !== null) {
    const record = compatibilityException;
    if (typeof record !== 'object' || Array.isArray(record)) {
      throw new TypeError('A compatibility exception must be a reviewed record');
    }
    const fields = ['boundary', 'owner', 'reason', 'evidence', 'review_by'];
    if (Object.keys(record).some(key => !fields.includes(key)) || fields.some(
      key => typeof record[key] !== 'string' || !record[key].trim()
    )) {
      throw new TypeError('Exception needs boundary, owner, reason, evidence and review_by');
    }
    if (isoDay(record.review_by) <= today) {
      throw new Error('Compatibility exception expired; reassess before use');
    }
    // No error-triggered retry or protocol/identity downgrade.
    groups += ':X25519:P-256';
  }
  return Object.freeze({
    minVersion: 'TLSv1.3',
    maxVersion: 'TLSv1.3',
    ecdhCurve: groups,
  });
}

/**
 * Options for a native Node TLS client. Preserve its normal CA trust handling.
 * Pass the real host/servername and any approved CA through the consuming client.
 * Do not combine with an existing secureContext unless it uses this same profile:
 * Node ignores these context options when an explicit secureContext is supplied.
 * Preserve stronger identity/pinning checks by composing them after a successful
 * built-in checkServerIdentity call; never silently replace them with this default.
 */
export function clientTlsOptions(policy) {
  const options = tlsContextOptions(policy);
  // Fail locally on unsupported native group configuration, before any connection.
  // Creating this context opens no listener, contacts no peer and loads no app.
  createSecureContext(options);
  return Object.freeze({
    ...options,
    rejectUnauthorized: true,
    checkServerIdentity,
  });
}

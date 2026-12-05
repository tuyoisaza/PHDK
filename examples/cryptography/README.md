# Native post-quantum reference configurations

These are scoped configuration examples for [PHDK's cryptography standard](../../PHDK_CRYPTOGRAPHY_STANDARD.md), not an installed provider, live connection or cryptographic library. No example opens sockets, provisions infrastructure, reads credentials or changes a global runtime setting. Reuse the existing project's interfaces and reviewed client/server policy.

## Node TLS

[node-tls-profile.mjs](node-tls-profile.mjs) constructs native TLS options. Its default is TLS 1.3 with `X25519MLKEM768` only, and client certificate/hostname verification enabled. Calling `clientTlsOptions()` constructs an in-memory native secure context to reject unavailable groups; this proves local option acceptance only. No catch-and-classical-retry path exists.

Use the helper only when the intended peer/client population supports this strict policy. A public listener with legacy clients must first have an explicit compatibility decision; changing its supported groups can interrupt those clients. The Node/OpenSSL build must be patched and maintained. A supported primitive in Node does not configure a platform's edge, a browser, another SDK or PostgreSQL server.

Example integration into an **existing** native Node HTTPS client:

```js
import https from 'node:https';
import { clientTlsOptions } from './node-tls-profile.mjs';

// Construct once for an identified supported peer; constructing an Agent sends
// no traffic. Actual requests remain within the product's authorized operation.
const agent = new https.Agent({ keepAlive: true, ...clientTlsOptions() });
```

The consumer still supplies the correct hostname and SNI through its normal client API. Keep normal trusted CA handling or the project's explicitly trusted private CA. Do not disable or weaken `checkServerIdentity`, set `rejectUnauthorized: false`, or disable TLS through environment variables. Preserve any approved extra identity or certificate/public-key pinning checks by composing them after a successful built-in `checkServerIdentity` call; blindly spreading this helper over a stronger existing verifier would remove that control. Node's built-in `fetch`/an SDK may use a different transport; a native `https.Agent` must not be claimed to configure every client.

Do not combine these options with an existing `secureContext` unless that context was rebuilt using the same protocol/group profile and approved trust settings. Node ignores context-construction options such as `ecdhCurve` when an explicit `secureContext` is supplied; spreading the helper's options last does not fix that. Apply the same profile to every selected server SNI context. Verify the context actually consumed by the connection.

If a reviewed per-peer exception permits classical interoperability, adapt the relevant inventory record into this small config record:

```js
const options = clientTlsOptions({ compatibilityException: {
  boundary: 'approved-peer-key-establishment',
  owner: 'project-security-owner',
  reason: 'Documented client interoperability constraint',
  evidence: 'docs/evidence/approved-compatibility.v1.md',
  review_by: 'YYYY-MM-DD', // Exclusive UTC deadline; today is already expired.
} });
```

The placeholder date is intentionally invalid until replaced. The fallback offer is `X25519MLKEM768:X25519:P-256` under TLS 1.3; a classical outcome is not `PQC_VERIFIED`. This exception does not let an old native stack ignore an unsupported hybrid group. Upgrade it within authorized scope or document a separately assessed native configuration. Source code cannot authenticate that the recorded owner's approval actually occurred.

Exception expiry is checked **only when options are constructed**. `review_by` is an exclusive UTC date: an exception dated today has already expired. The consumer must revalidate with the current date before new connections, keep the agent/context limited to the approved peer, and retire or rebuild affected pooled contexts and cached sessions before that deadline; an agent created earlier does not enforce expiry on its own. Reuse an existing connection lifecycle to enforce this limit rather than adding a scheduler. Operational callers must not pass the test-only `asOf` input to backdate a decision.

For an existing Node TLS listener, `tlsContextOptions()` supplies only protocol/group settings; retain its own certificates, key custody, identity/client-auth policy and approved listener implementation. No server is included or launched here. Use existing vendor defaults if they already implement the approved policy, instead of duplicating global overrides.

## OpenSSL

[openssl-hybrid.cnf](openssl-hybrid.cnf) is a minimal strict TLS fragment for OpenSSL 3.5 or another verified supporting build. Integrate it into a specific service's existing configuration only after reviewing provider initialization, trust settings and FIPS requirements. Do not install it globally or replace a working provider configuration by copying this example. It does not contain CA trust, certificates or keys.

## PostgreSQL

PostgreSQL 18 documents `ssl_groups`; the accepted names depend on linked OpenSSL. A compatible server can express the strict profile in its existing approved configuration as:

```conf
# Illustrative fragment only; not a complete server configuration.
ssl = on
ssl_min_protocol_version = 'TLSv1.3'
ssl_groups = 'X25519MLKEM768'
```

Native support on the server and client, actual peer identities, the driver's option mapping and existing certificate/key setup must all be verified. Do not paste this into an older PostgreSQL release or treat a Node helper as database-server configuration. Apply any live database/provider change only with its own authorization and assess client compatibility first. Where libpq is used, `sslmode=verify-full` provides certificate and hostname checks; JavaScript drivers have their own option semantics.

Neither PostgreSQL's default classical groups nor Railway's public TLS 1.3 support establish PQC. Browser→edge, edge→origin and application→database are independent boundaries. Private WireGuard transport is not proof of PQC key establishment.

## Inventory and offline checks

[inventory.example.json](inventory.example.json) is explicitly synthetic. Its SHA and references do not describe any product; do not copy fixture proof into a security report. Validate the fixed-date example from the canonical checkout:

```sh
python3 scripts/phdk_crypto_validate.py examples/cryptography/inventory.example.json --as-of 2026-12-05
node --test tests/test_crypto_tls_profile.mjs
```

In a downstream project run its inspected local tests through `PHDK test` using the existing runner and actual paths. These checks are hermetic: no TLS listener, handshake, provider call or database. The Node test includes native context creation and explicit option/fallback failure behavior; inventory consistency is not runtime assurance. Effective verification needs current authorized evidence of the group negotiated for the named peer/environment/revision, with the authentication scope recorded separately. No live verification command is automatically added to the local profile.

References: [Node TLS](https://nodejs.org/api/tls.html), [OpenSSL groups](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/), [PostgreSQL 18](https://www.postgresql.org/docs/18/runtime-config-connection.html), [libpq TLS](https://www.postgresql.org/docs/current/libpq-ssl.html). Recheck exact deployed support before use.

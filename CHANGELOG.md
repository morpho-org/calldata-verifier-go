# Changelog

## Unreleased

- Verifies Midnight BlueFallbackRolling configuration and roll calls built by
  `@morpho-org/morpho-sdk@10.14.0`, with action-level TypeScript parity against
  `@morpho-org/calldata-verifier@0.12.0`. Other action and proof rules are unchanged.

- Matches [`@morpho-org/calldata-verifier@0.9.0`](https://www.npmjs.com/package/@morpho-org/calldata-verifier/v/0.9.0).
- Vault V2 Midnight adapter buys require three-field callback data with a zero
  `boundContract`. Legacy two-field data and nonzero bound contracts are
  rejected.
- Ships the SDK's ZeroExLeverageBundlesV1 addresses. Unlimited approvals are
  accepted only for shipped bundles. Remove conflicting custom registry
  entries on the newly supported chains.

- Adds an optional `max_reallocation_penalty_bps` cap of 0–200 basis points
  per Blue allocator leg for borrow (including with collateral), withdraw, and
  refinance. Omitting the cap still requires zero penalty.

## v0.4.0 (planned)

- Matches [`@morpho-org/calldata-verifier@0.4.0`](https://www.npmjs.com/package/@morpho-org/calldata-verifier/v/0.4.0).
- Rejects Midnight borrow and borrow-take deadlines later than two hours
  before maturity. A deadline exactly at the cutoff is accepted.
- Accepts repeated market-funded Blue reallocation routes while continuing
  to reject repeated idle-funded destinations.

## v0.3.0 (planned)

- Matches
  [`@morpho-org/calldata-verifier@0.3.0`](https://www.npmjs.com/package/@morpho-org/calldata-verifier/v/0.3.0).
- Verifies Midnight `make_lend`, `make_borrow`, `make_repay`, and
  `make_withdraw` calls against their decompressed offer payload, rebuilt offer
  tree, and activated root, including `make_lend` funded from a variable-rate
  Blue market.
- Adds `PriceRatifierV1`, `RateRatifierV1`, and
  `MidnightBlueBuyCallbackFactory` to `Deployment` and the shipped registry.

## v0.2.0

- First Go release, matching
  [`@morpho-org/calldata-verifier@0.2.0`](https://www.npmjs.com/package/@morpho-org/calldata-verifier/v/0.2.0).
  It verifies supported Vault, Blue, and Midnight calldata offline, with
  optional ES256 Action Proof verification.
- Supports native-funded standalone Midnight collateral supply without changing
  the direct core route. The registry includes Midnight deployments on eight
  additional chains.
- Known limits: Vault native funding checks a budget but does not require a
  nonzero value. Midnight `make_*` actions are unsupported. Static
  verification is not a simulation or a check of current chain state. See
  [known limitations](README.md#known-limitations).

## Versioning policy

Go follows the matched TypeScript version for coordinated releases when that
version is available as a new, higher Go tag. Go-only fixes bump the Go patch
version without changing the TypeScript baseline. If versions have diverged,
choose the next appropriate Go SemVer rather than reusing or moving a tag.
Tags are immutable, and each Go release records its matched TypeScript version.

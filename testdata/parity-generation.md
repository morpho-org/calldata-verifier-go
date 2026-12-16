# Regenerate TypeScript parity fixtures

Use a clean checkout of [the public SDK source](https://github.com/morpho-org/sdks)
at the revision in `generate-snapshot.ts`, with its lockfile dependencies installed.
The pin is the `gitCommit` in the [published 0.9.0 npm provenance](https://registry.npmjs.org/-/npm/v1/attestations/@morpho-org%2fcalldata-verifier@0.9.0).
From this repository's root, run:

```sh
bun generate-snapshot.ts /path/to/pinned-sdk-checkout
```

The snapshot generator also runs `generate-parity.py`, which uses Python
3.9+ and Node.js 22+ to run the pinned Vitest suite with an in-memory capture
plugin. It updates the parity fixtures for
every action family on the current branch, including Action Proof where
present. Proofs created by the TypeScript tests use reproducible test-only
keys and signatures during capture. The plugin does not edit the SDK
checkout or require new SDK exports. It fixes the property-test seed for
reproducible fixture bytes while keeping the upstream run counts.
Tests with custom bundle addresses capture the test registry separately from
the calldata. The test that mocks the shipped Base bundle as custom is mapped
to a Go unit test against a custom bundle; the mock does not carry over to
the published verifier.

To compare regenerated parity fixtures without rewriting them, run:

```sh
python3 generate-parity.py /path/to/pinned-sdk-checkout --check
```

Use `python` instead of `python3` on Windows. Git attributes preserve the
committed bytes of the generated JSON and copied proof fixtures even when
`core.autocrlf` is enabled.

When bumping the pin, update `vectorRevision` in `verifier_test.go`, review
the line-based exclusions and JSON input adaptations in `generate-parity.py`
and `capture-parity.mjs`, and refresh the declaration inventory if present.
Then run `go test -race ./...`. CI checks that every parity fixture's revision
matches the generator and embedded snapshot and replays the fixtures offline.

To also replay the committed expectations against both module formats of the
published npm verifier, use Node.js 26.13.1, Python 3.11+, curl, and GNU tar.
From a clean checkout, run:

```sh
python3 testdata/npm-parity/install.py
node --permission --allow-fs-read="$PWD/testdata" testdata/npm-parity/replay.mjs
```

The npm lock pins the SDK workspace packages to their versions at the source
revision, including `morpho-ts@4.8.0`. The recorded routes and the other Base
leverage cases use the same shipped bundle.

The npm check covers every captured case and shared vector. For malformed
inputs that Go rejects during JSON decoding, it checks the separately recorded
TypeScript error. CI downloads a checksum-pinned Node.js archive and removes
npm and Corepack. The installer verifies the SHA-512 integrity of every npm
tarball in the lockfile and extracts it without running package code. The
replay runs with no Node.js network permission.
Byte-for-byte regeneration requires access to the pinned source checkout, so
run the companion command with `--check` before publishing a fixture update.

## Midnight BlueFallbackRolling

The rolling fixture and registry overlay use public SDK revision
`512b464963248cb17253c4273d0159af0d7d16d6`, the published TypeScript
verifier 0.12.0's npm provenance. With the frozen lockfile installed in a clean
checkout at that revision, run:

```sh
bun generate-snapshot.ts /path/to/sdk-10.14.0 --midnight-rolling
python3 generate-parity.py /path/to/sdk-10.14.0 --midnight-rolling --check
```

This captures the rolling SDK-builder and rule suites and regenerates only
the rolling ABI and deployment overlay. All other fixtures keep their original
pin. See [CONTRIBUTING.md](../CONTRIBUTING.md) for both locked npm replays.

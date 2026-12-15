import argparse
import base64
import collections
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
fixture_dir = root / 'testdata'
paired_leverage_revision = "10e0c38c38e752459b1885618f27255389efd3c2"
paired_leverage_cases = "accepts the Lever plan and its approvals|accepts a Delever TransactionPlan with its authorization"
owner = {
    "actionProof": "proof",
    "blue": "blue",
    "blueSdk": "blue",
    "leverage": "leverage",
    "leverage.swapFee": "leverage",
    "leverageRecordedRoutes": "leverage",
    "midnight": "midnight",
    "midnightAdapter": "adapter",
    "midnightAdapterSdk": "adapter",
    "midnightMakers": "makers",
    "midnightSdk": "midnight",
    "midnightOffers": "offers",
    "midnightOffersSdk": "offers",
    "vaultSdk": "vault",
    "verifyCalldata": "vault",
}
js_only = {
    ("actionProof", 371): "The Go proof fields are byte slices; JS arrays are a distinct runtime type.",
    ("actionProof", 383): "JavaScript realm identity does not apply to Go byte slices.",
    ("actionProof", 401): "JS byte-view branding and Symbol.toStringTag are not Go input types.",
    ("actionProof", 425): "Array-like objects cannot be passed as a Go slice of calls. The signed-response variant is replayed separately.",
    ("actionProof", 587): "The Go proof body is a field on a value struct, not a JavaScript getter.",
    ("actionProof", 602): "The JS test uses a mocked SHA call to mutate the caller's buffer mid-verification. Go clones the body before hashing and parsing; concurrent mutation is a data race.",
    ("verifyCalldata", 48): "Go requires a string action in a typed intent; JavaScript coercion does not apply.",
    ("verifyCalldata", 840): "TypeScript compile-time union and required-property assertions do not apply to Go's struct API.",
    **{("verifyCalldata", i): "The JavaScript SDK import-boundary assertions do not apply to the Go module." for i in [923, 934, 954]},
}
mapped = {
    **{("checks", i): "TestCheckNumericBounds" for i in [28, 41]},
    **{("checks", i): "TestApprovalAndCanonicalEncoding" for i in [64, 73, 87, 100, 113]},
    **{("actionProof", i): "TestActionProofBinding" for i in [326, 337, 454, 508, 519, 527, 538, 625, 641, 654]},
    **{("actionProof", i): "TestActionProofVectors" for i in [464, 494]},
    ("verifyCalldata", 38): "TestVaultVectors",
    ("verifyCalldata", 76): "TestCalldataCallJSON",
    ("blue", 33): "TestBlueVectors",
    ("midnight", 51): "TestMidnightMarketVectors",
    ("midnightMakers", 869): "TestMidnightBundleCallbackDeployments",
    ("leverage", 200): "TestBlueLeveragePrerequisites (the TypeScript test mocks a shipped bundle as custom)",
    ("leverage", 252): "TestBlueLeverageActions",
}
json_type_errors = {
    ("verifyCalldata", 86, "calls"): "",
    ("verifyCalldata", 126, "chain_id"): "chain_id",
    ("verifyCalldata", 198, "max_fee_bps"): "max_fee_bps",
    ("verifyCalldata", 806, "market"): "market",
    ("blue", 129, "market"): "market",
    ("midnightOffers", 280, "groups"): "groups",
    ("actionProof", 275, "proof.exchange"): "RequestID",
}

def requires_type_rejection(source, line, intent, calls, proof, error):
    key = (source, line, error["field"])
    if key not in json_type_errors:
        return None
    field = json_type_errors[key]
    mismatch = (
        (field == "" and calls is not None and not isinstance(calls, list)) or
        (field in ("chain_id", "max_fee_bps") and isinstance(intent[field], float)) or
        (field == "market" and isinstance(intent["market"], int)) or
        (field == "groups" and any(isinstance(g, int) for g in (intent.get("groups") or []))) or
        (field == "RequestID" and isinstance(proof["response"]["requestId"], int))
    )
    return field if mismatch else None

def arg(value):
    if isinstance(value, dict):
        if "$bigint" in value:
            return value["$bigint"]
        return {k.lower(): arg(v) for k, v in value.items()}
    if isinstance(value, list):
        return [arg(v) for v in value]
    if isinstance(value, int) and not isinstance(value, bool):
        return str(value)
    if isinstance(value, str) and value.startswith("0x"):
        return value.lower()
    return value

def summary(call):
    return dict(call=call["call"], functionName=call["functionName"],
                args=arg(call.get("args", [])),
                calls=[summary(c) for c in call.get("calls", [])])

def as_bytes(x):
    if isinstance(x, dict):
        x = x.get("$bytes", x.get("data"))
    return base64.b64encode(bytes(x)).decode() if isinstance(x, list) else x

def entries(capture, paired_leverage):
    for raw in capture.read_text().splitlines():
        data = json.loads(raw)
        source = data["file"].removesuffix(".test.ts")
        if not paired_leverage and ((source, data["line"]) in js_only or (source, data["line"]) in mapped):
            continue
        intent, calls, *options = data["input"]
        v = dict(intent=intent, calls=calls)
        if "registry" in data:
            v["registry"] = data["registry"]
        if data.get("error"):
            v["error"] = data["error"]
        else:
            v["decoded"] = [summary(call) for call in data["out"]]
        if options and options[0].get("proof") is not None:
            proof = options[0]["proof"]
            for side in ("response", "request"):
                proof[side]["body"] = as_bytes(proof[side].get("body"))
            if isinstance(proof.get("now"), dict):
                proof["now"] = proof["now"]["$number"]
            v["proof"] = proof
        if data.get("error"):
            field = requires_type_rejection(source, data["line"], intent, calls, v.get("proof"), data["error"])
            if field is not None:
                v["jsonTypeError"] = field
            if ((source, data["line"]) == ("verifyCalldata", 126) and isinstance(intent["chain_id"], int)
                    or (source, data["line"]) == ("leverage", 587)):
                v["hasCause"] = True
        yield "paired-leverage" if paired_leverage else owner[source], f'{data["file"]}:{data["line"]}', v

def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("checkout", type=Path)
    cli.add_argument("--check", action="store_true")
    cli.add_argument("--paired-leverage", action="store_true")
    args = cli.parse_args()
    checkout = args.checkout.resolve()
    git = lambda *a: subprocess.check_output(["git", "-C", checkout, *a], text=True).strip()
    revision = paired_leverage_revision if args.paired_leverage else re.search(
        r'^const revision = "([a-f0-9]{40})";$', (root / "generate-snapshot.ts").read_text(), re.M)[1]
    if git("rev-parse", "HEAD") != revision or git("status", "--porcelain", "--untracked-files=no"):
        cli.error(f"expected a clean SDK checkout at {revision}")
    with tempfile.TemporaryDirectory(prefix="calldata-parity-") as work:
        capture = Path(work) / "capture.ndjson"
        command = ["node", checkout / "node_modules/vitest/vitest.mjs", "run",
                   "--config", root / "capture-parity.mjs", "--configLoader", "runner"]
        if args.paired_leverage:
            command += ["packages/calldata-verifier/src/leverage.test.ts", "-t", paired_leverage_cases]
        subprocess.run(
            command,
            cwd=checkout, check=True,
            env={**os.environ, "PARITY_SDK_CHECKOUT": str(checkout), "PARITY_CAPTURE": str(capture)},
        )
        vectors = list(entries(capture, args.paired_leverage))
    grouped = collections.defaultdict(lambda: collections.defaultdict(dict))
    for family, name, vector in vectors:
        compact = json.dumps(vector, separators=(",", ":"), sort_keys=True)
        grouped[family][name][compact] = vector
    stale = []
    families = {"paired-leverage": "parity_test.go"} if args.paired_leverage else {
        "adapter": "midnight_adapter_test.go", "blue": "blue_test.go",
        "leverage": "blue_leverage_test.go", "makers": "midnight_makers_test.go",
        "midnight": "midnight_test.go", "offers": "midnight_offers_test.go",
        "proof": "action_proof_test.go", "vault": "parity_test.go",
    }
    for family, test_file in families.items():
        if not (root / test_file).is_file():
            continue
        path = fixture_dir / f"ts-parity-{family}.json"
        declarations = grouped[family]
        if not declarations:
            raise SystemExit(f"No verifier cases captured for {path.name}")
        strings = {}
        def pool(value):
            if isinstance(value, dict):
                return {k: pool(v) for k, v in value.items()}
            if isinstance(value, list):
                return [pool(v) for v in value]
            if isinstance(value, str) and len(value) >= 100:
                return f"$p{strings.setdefault(value, len(strings))}"
            return value

        rows = [dict(name=f"{name}/{n}", **pool(vector))
                for name, cases in sorted(declarations.items(), key=lambda row: (row[0].split(":")[0], int(row[0].split(":")[1])))
                for n, vector in enumerate(cases.values(), 1)]
        output = (
            '{\n  "revision": "' + revision + '",\n  "strings": [\n'
            + ",\n".join("    " + json.dumps(s) for s in strings)
            + '\n  ],\n  "cases": [\n'
            + ",\n".join("    " + json.dumps(row, separators=(",", ":"), sort_keys=True) for row in rows)
            + '\n  ]\n}\n'
        )
        # Keep private hostnames out of the published fixtures.
        data = re.sub(r"(?i)(?<![\w.-])(?:[a-z0-9-]+\.)+morpho\.dev(?![\w.-])",
                      "api.example.com", output).encode("utf-8")
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                stale.append(path.name)
        else:
            path.write_bytes(data)
        print(f"{path.name}: {len(declarations)} declarations, {len(rows)} cases")
    if stale:
        raise SystemExit("Stale parity fixtures: " + ", ".join(stale))

if __name__ == "__main__":
    main()

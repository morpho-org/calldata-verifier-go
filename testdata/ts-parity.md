# TypeScript test parity

Reference: the source of `@morpho-org/calldata-verifier@0.4.0`,
`139ecfe925f61b48b3f06c0eb9add6e5bc6717c4`.

All **269 declarations** are accounted for: **24 mapped** to existing Go
tests, **236 ported** as **937 distinct verifier inputs**, and **9 JS-only**.
A declaration using `it.each` or `test.each` may expand to multiple tests. The
parenthesized counts below are distinct verifier inputs per ported declaration,
including distinct verifier calls made within a single test.

The six `ts-parity-*.json` files were recorded by running the pinned suite with a
test-only wrapper around `verifyCalldata`. They preserve the inputs, decoded call
trees and ABI arguments, or the reported error class, field and call ID. The Go
replay normalizes ABI integers to decimal strings, hex to lowercase, and tuple
field names to lowercase so it compares values rather than language types. If an
input cannot enter the typed API, the replay checks that Go's JSON decoder
rejects it instead. Long repeated fixture strings are stored once per file and
referenced by `$p<N>` (a zero-based index into `strings`). Go tests require no
TypeScript checkout, JavaScript runtime, or network access.
See [regeneration instructions](parity-generation.md) when updating the pin.

| TypeScript source | Declaration | Layer | Go counterpart |
| --- | --- | --- | --- |
| `actionProof.test.ts:148` | rejects b64=%j without crit | 6 | Ported: `TestParityProof/actionProof.test.ts:148` (4) |
| `actionProof.test.ts:163` | rejects invalid proof JWK $field | 6 | Ported: `TestParityProof/actionProof.test.ts:163` (9) |
| `actionProof.test.ts:188` | rejects a string-coercible JWK %s | 6 | Ported: `TestParityProof/actionProof.test.ts:188` (2) |
| `actionProof.test.ts:199` | rejects invalid proof header $field | 6 | Ported: `TestParityProof/actionProof.test.ts:199` (8) |
| `actionProof.test.ts:222` | rejects an independently signed invalid $field claim | 6 | Ported: `TestParityProof/actionProof.test.ts:222` (5) |
| `actionProof.test.ts:250` | rejects $field | 6 | Ported: `TestParityProof/actionProof.test.ts:250` (7) |
| `actionProof.test.ts:279` | rejects a correctly signed response whose data is not an object | 6 | Ported: `TestParityProof/actionProof.test.ts:279` (1) |
| `actionProof.test.ts:291` | rejects the signed exchange with an invalid $field | 6 | Ported: `TestParityProof/actionProof.test.ts:291` (3) |
| `actionProof.test.ts:336` | rejects a signed null $claim | 6 | Ported: `TestParityProof/actionProof.test.ts:336` (2) |
| `actionProof.test.ts:347` | rejects a caller-supplied infinite verification time | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:358` | rejects a finite verification time outside the supported date range | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:369` | rejects a signed negative not-before date outside the numeric range | 6 | Ported: `TestParityProof/actionProof.test.ts:369` (1) |
| `actionProof.test.ts:382` | rejects a mismatch in the signed request method alone | 6 | Ported: `TestParityProof/actionProof.test.ts:382` (1) |
| `actionProof.test.ts:395` | requires %s body bytes, not an array | 6 | JS-only: The Go proof fields are byte slices; JS arrays are a distinct runtime type. |
| `actionProof.test.ts:410` | accepts a cross-realm Uint8Array as the %s body | 6 | JS-only: JavaScript realm identity does not apply to Go byte slices. |
| `actionProof.test.ts:428` | rejects a %s body with the wrong byte view (%p) | 6 | JS-only: JS byte-view branding and Symbol.toStringTag are not Go input types. |
| `actionProof.test.ts:452` | rejects caller-provided array-like calls even when all fields match | 6 | JS-only: Array-like objects cannot be passed as a Go slice of calls. The signed-response variant is replayed separately. |
| `actionProof.test.ts:461` | rejects signed array-like calls even when all fields match | 6 | Ported: `TestParityProof/actionProof.test.ts:461` (1) |
| `actionProof.test.ts:475` | wraps a malformed base64url quantum in a typed proof error | 6 | Ported: `TestParityProof/actionProof.test.ts:475` (1) |
| `actionProof.test.ts:484` | rejects extra unsigned calls even when every signed call matches | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:494` | $name | 6 | Mapped: `TestActionProofVectors` |
| `actionProof.test.ts:519` | rejects a proof with a different expected issuer | 6 | Ported: `TestParityProof/actionProof.test.ts:519` (1) |
| `actionProof.test.ts:528` | only prepared successful approvals allow calls to execute | 6 | Mapped: `TestActionProofVectors` |
| `actionProof.test.ts:545` | rejects a proof without a caller-supplied verification time | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:558` | returns the same decoded calls as the synchronous two-argument path | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:566` | still checks calls statically after authenticating them | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:577` | rejects a byte change that leaves the parsed response identical | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:592` | rejects a change to only response.$field | 6 | Ported: `TestParityProof/actionProof.test.ts:592` (2) |
| `actionProof.test.ts:609` | rejects a change to only request.contentType | 6 | Ported: `TestParityProof/actionProof.test.ts:609` (1) |
| `actionProof.test.ts:626` | hashes and parses a single response body snapshot | 6 | JS-only: The Go proof body is a field on a value struct, not a JavaScript getter. |
| `actionProof.test.ts:643` | parses the authenticated copy after the original response buffer changes | 6 | JS-only: The JS test uses a mocked SHA call to mutate the caller's buffer mid-verification. Go uses synchronous stdlib SHA; mutating the caller's bytes concurrently would be a data race. Go clones the body before hashing and parsing. |
| `actionProof.test.ts:668` | rejects a call with a different %s | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:684` | rejects reordered or missing calls | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:697` | rejects a different chain | 6 | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:711` | rejects a correctly signed prepared response without a chain ID | 6 | Ported: `TestParityProof/actionProof.test.ts:711` (1) |
| `blue.test.ts:32` | verifies %s and rejects a different market | 3 | Mapped: `TestBlueVectors` |
| `blue.test.ts:50` | checks the amount, fees, and allowed approval spender | 3 | Ported: `TestParityBlue/blue.test.ts:50` (7) |
| `blue.test.ts:99` | rejects a Blue fee above the requested rate but within max_fee_bps | 3 | Ported: `TestParityBlue/blue.test.ts:99` (2) |
| `blue.test.ts:110` | rejects a fee over the caller cap on $intent.action | 3 | Ported: `TestParityBlue/blue.test.ts:110` (4) |
| `blue.test.ts:125` | rejects a Blue withdrawal selector for a supply | 3 | Ported: `TestParityBlue/blue.test.ts:125` (1) |
| `blue.test.ts:143` | rejects a non-string Blue market with a typed error | 3 | Ported: `TestParityBlue/blue.test.ts:143` (1) |
| `blue.test.ts:156` | rejects a zero encoded Blue supply even if the requested amount is zero | 3 | Ported: `TestParityBlue/blue.test.ts:156` (1) |
| `blue.test.ts:183` | rejects unknown units on fixed-asset and position amounts | 3 | Ported: `TestParityBlue/blue.test.ts:183` (2) |
| `blue.test.ts:201` | requires authorization for native Blue supply | 3 | Ported: `TestParityBlue/blue.test.ts:201` (6) |
| `blue.test.ts:265` | rejects a missing amount on $intent.action | 3 | Ported: `TestParityBlue/blue.test.ts:265` (2) |
| `blue.test.ts:275` | rejects native Blue funding with an embedded ERC-2612 permit | 3 | Ported: `TestParityBlue/blue.test.ts:275` (2) |
| `blue.test.ts:316` | rejects unauthorized or duplicated delegation | 3 | Ported: `TestParityBlue/blue.test.ts:316` (2) |
| `blue.test.ts:337` | rejects Blue authorization with invalid %s | 3 | Ported: `TestParityBlue/blue.test.ts:337` (3) |
| `blue.test.ts:372` | requires a zero approval to be followed by a positive approval | 3 | Ported: `TestParityBlue/blue.test.ts:372` (5) |
| `blue.test.ts:424` | rejects unnecessary Blue authorization on a repay without collateral changes | 3 | Ported: `TestParityBlue/blue.test.ts:424` (1) |
| `blue.test.ts:436` | rejects an approval when Blue calldata does not pull tokens | 3 | Ported: `TestParityBlue/blue.test.ts:436` (1) |
| `blue.test.ts:448` | rejects native value when a Blue borrow does not pull collateral | 3 | Ported: `TestParityBlue/blue.test.ts:448` (2) |
| `blue.test.ts:473` | rejects zero exact amounts that match the unused calldata slot | 3 | Ported: `TestParityBlue/blue.test.ts:473` (2) |
| `blue.test.ts:490` | rejects an exact withdraw with a $rule | 3 | Ported: `TestParityBlue/blue.test.ts:490` (2) |
| `blue.test.ts:517` | distinguishes repay-all from an exact share repay | 3 | Ported: `TestParityBlue/blue.test.ts:517` (1) |
| `blue.test.ts:527` | rejects a larger maxRepayAssets on an exact-assets repay | 3 | Ported: `TestParityBlue/blue.test.ts:527` (2) |
| `blue.test.ts:549` | rounds down the referral fee when checking an exact-assets repay cap | 3 | Ported: `TestParityBlue/blue.test.ts:549` (3) |
| `blue.test.ts:604` | rejects malformed embedded Morpho authorization signatures | 3 | Ported: `TestParityBlue/blue.test.ts:604` (4) |
| `blue.test.ts:634` | rejects a standalone authorization before an embedded authorization | 3 | Ported: `TestParityBlue/blue.test.ts:634` (3) |
| `blue.test.ts:668` | rejects an altered refinance destination | 3 | Ported: `TestParityBlue/blue.test.ts:668` (1) |
| `blue.test.ts:678` | requires the liquidation buffer for $intent.action | 3 | Ported: `TestParityBlue/blue.test.ts:678` (3) |
| `blue.test.ts:754` | checks embedded funding permit kinds and ABI payloads | 3 | Ported: `TestParityBlue/blue.test.ts:754` (7) |
| `blue.test.ts:808` | accepts distinct idle and market sources, and rejects invalid reallocations | 3 | Ported: `TestParityBlue/blue.test.ts:808` (13) |
| `blue.test.ts:917` | checks both legs when a borrow or repay includes collateral | 3 | Ported: `TestParityBlue/blue.test.ts:917` (2) |
| `blue.test.ts:932` | rejects an unexpected $changed on a Blue collateral supply | 3 | Ported: `TestParityBlue/blue.test.ts:932` (5) |
| `blue.test.ts:992` | rejects unexpected $changed in a Blue borrow with no supply | 3 | Ported: `TestParityBlue/blue.test.ts:992` (2) |
| `blue.test.ts:1026` | rejects unexpected $changed in a Blue repay with no withdrawal | 3 | Ported: `TestParityBlue/blue.test.ts:1026` (2) |
| `blue.test.ts:1065` | rejects a zero-asset reallocation in $intent.action | 3 | Ported: `TestParityBlue/blue.test.ts:1065` (2) |
| `blue.test.ts:1134` | rejects encoded repayment %s for a Blue collateral-only withdrawal | 3 | Ported: `TestParityBlue/blue.test.ts:1134` (5) |
| `blue.test.ts:1178` | rejects a zero maximum in an all-mode Blue repay | 3 | Ported: `TestParityBlue/blue.test.ts:1178` (2) |
| `blue.test.ts:1205` | does not allow an all-withdrawal fee to pay another account | 3 | Ported: `TestParityBlue/blue.test.ts:1205` (1) |
| `blue.test.ts:1212` | does not allow a repay-only call to withdraw collateral | 3 | Ported: `TestParityBlue/blue.test.ts:1212` (1) |
| `blueSdk.test.ts:62` | requires the Base bundle for a Base Blue supply | 3 | Ported: `TestParityBlue/blueSdk.test.ts:62` (2) |
| `blueSdk.test.ts:84` | verifies an ERC-2612 permit encoded by the Blue supply builder | 3 | Ported: `TestParityBlue/blueSdk.test.ts:84` (1) |
| `blueSdk.test.ts:129` | verifies an SDK-built Blue withdraw in all mode and rejects $pair | 3 | Ported: `TestParityBlue/blueSdk.test.ts:129` (3) |
| `blueSdk.test.ts:160` | verifies an SDK-built Blue repay in all mode and rejects $pair | 3 | Ported: `TestParityBlue/blueSdk.test.ts:160` (4) |
| `blueSdk.test.ts:201` | rejects changing only the shares on an SDK-built exact-share repay | 3 | Ported: `TestParityBlue/blueSdk.test.ts:201` (2) |
| `blueSdk.test.ts:239` | verifies an SDK-built Blue withdraw with an idle reallocation and rejects a tampered one | 3 | Ported: `TestParityBlue/blueSdk.test.ts:239` (3) |
| `blueSdk.test.ts:371` | verifies SDK-built $intent.action and rejects modified parameters | 3 | Ported: `TestParityBlue/blueSdk.test.ts:371` (57) |
| `checks.test.ts:26` | rejects %s as an unsigned decimal amount | 2 | Mapped: `TestCheckNumericBounds` |
| `checks.test.ts:39` | rejects invalid referral bps %j with a zero encoded fee | 2 | Mapped: `TestCheckNumericBounds` |
| `checks.test.ts:62` | rejects ETH sent to a token approval | 2 | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:71` | rejects a token transfer in place of an approval | 2 | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:85` | rejects trailing bytes only in nested calldata | 2 | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:100` | rejects calldata with %s | 2 | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:116` | rejects an odd hex suffix even when the decoded arguments are unchanged | 2 | Mapped: `TestApprovalAndCanonicalEncoding` |
| `midnight.test.ts:39` | rejects all mode and unknown units on collateral supplies | 4 | Ported: `TestParityMidnight/midnight.test.ts:39` (2) |
| `midnight.test.ts:54` | verifies %s and rejects another market | 4 | Mapped: `TestMidnightMarketVectors` |
| `midnight.test.ts:66` | rejects a $intent.action deadline less than two hours before maturity | 4 | Ported: `TestParityMidnight/midnight.test.ts:66` (4) |
| `midnight.test.ts:112` | rejects different amounts and fees | 4 | Ported: `TestParityMidnight/midnight.test.ts:112` (2) |
| `midnight.test.ts:125` | rejects $fixture.intent.action with the wrong repay type | 4 | Ported: `TestParityMidnight/midnight.test.ts:125` (4) |
| `midnight.test.ts:152` | rejects a full direct repay with asset cap %s | 4 | Ported: `TestParityMidnight/midnight.test.ts:152` (3) |
| `midnight.test.ts:189` | rejects a Midnight fee above the requested rate but within max_fee_bps | 4 | Ported: `TestParityMidnight/midnight.test.ts:189` (2) |
| `midnight.test.ts:200` | accepts no guard on $intent.action | 4 | Ported: `TestParityMidnight/midnight.test.ts:200` (3) |
| `midnight.test.ts:209` | checks approval tokens and authorization spender, owner, uniqueness and route | 4 | Ported: `TestParityMidnight/midnight.test.ts:209` (6) |
| `midnight.test.ts:265` | rejects a registered spender that is not the Midnight call target | 4 | Ported: `TestParityMidnight/midnight.test.ts:265` (2) |
| `midnight.test.ts:284` | requires an approval to cover the encoded pull on $intent.action | 4 | Ported: `TestParityMidnight/midnight.test.ts:284` (4) |
| `midnight.test.ts:306` | requires a zero approval to be immediately followed by a positive approval | 4 | Ported: `TestParityMidnight/midnight.test.ts:306` (4) |
| `midnight.test.ts:344` | rejects a Midnight prerequisite with %s authorization | 4 | Ported: `TestParityMidnight/midnight.test.ts:344` (2) |
| `midnight.test.ts:380` | checks the side, units, maker, and receiver of a borrow | 4 | Ported: `TestParityMidnight/midnight.test.ts:380` (4) |
| `midnight.test.ts:441` | rejects a Midnight borrow with $change | 4 | Ported: `TestParityMidnight/midnight.test.ts:441` (4) |
| `midnight.test.ts:491` | rejects a Midnight borrow with $change | 4 | Ported: `TestParityMidnight/midnight.test.ts:491` (2) |
| `midnight.test.ts:537` | rejects a Midnight lend with $change | 4 | Ported: `TestParityMidnight/midnight.test.ts:537` (2) |
| `midnight.test.ts:579` | rejects a direct repay with tampered flags, fills or collateral receiver | 4 | Ported: `TestParityMidnight/midnight.test.ts:579` (7) |
| `midnight.test.ts:678` | rejects a zero collateral receiver on a %s repay with a withdrawal | 4 | Ported: `TestParityMidnight/midnight.test.ts:678` (4) |
| `midnight.test.ts:751` | rejects loan-token approval when direct repay only withdraws collateral | 4 | Ported: `TestParityMidnight/midnight.test.ts:751` (3) |
| `midnight.test.ts:811` | checks zero and whole-balance collateral withdrawals on $intent.action ($intent.amount.unit) | 4 | Ported: `TestParityMidnight/midnight.test.ts:811` (20) |
| `midnight.test.ts:908` | accepts a zero collateral receiver on repay-only $intent.action | 4 | Ported: `TestParityMidnight/midnight.test.ts:908` (2) |
| `midnight.test.ts:959` | rejects a zero exact buy target | 4 | Ported: `TestParityMidnight/midnight.test.ts:959` (1) |
| `midnight.test.ts:984` | rejects a finite units target for a full direct repay | 4 | Ported: `TestParityMidnight/midnight.test.ts:984` (2) |
| `midnight.test.ts:1013` | rejects an assets selector for a full direct repay even with a maximum target | 4 | Ported: `TestParityMidnight/midnight.test.ts:1013` (1) |
| `midnight.test.ts:1039` | rejects a market repay with a maximum target in $unit mode | 4 | Ported: `TestParityMidnight/midnight.test.ts:1039` (2) |
| `midnight.test.ts:1078` | rejects an all-mode Midnight withdrawal via a units-target sell bundle | 4 | Ported: `TestParityMidnight/midnight.test.ts:1078` (1) |
| `midnight.test.ts:1106` | rejects a decoded Midnight offer-publication selector as a market action | 4 | Ported: `TestParityMidnight/midnight.test.ts:1106` (1) |
| `midnight.test.ts:1157` | rejects a selector for $wrong.intent.action when verifying $requested.intent.action | 4 | Ported: `TestParityMidnight/midnight.test.ts:1157` (3) |
| `midnight.test.ts:1190` | rejects zero exact core withdrawal and collateral amounts | 4 | Ported: `TestParityMidnight/midnight.test.ts:1190` (2) |
| `midnight.test.ts:1240` | checks native value against the pull and verifies wrapped native token | 4 | Ported: `TestParityMidnight/midnight.test.ts:1240` (5) |
| `midnight.test.ts:1345` | rejects rate guards that cannot be verified from calldata | 4 | Ported: `TestParityMidnight/midnight.test.ts:1345` (2) |
| `midnight.test.ts:1362` | rejects wrong-side and unknown guards on %o | 4 | Ported: `TestParityMidnight/midnight.test.ts:1362` (8) |
| `midnight.test.ts:1382` | rejects a missing amount on $intent.action | 4 | Ported: `TestParityMidnight/midnight.test.ts:1382` (3) |
| `midnight.test.ts:1396` | rejects malformed collateral withdrawal requests with typed errors | 4 | Ported: `TestParityMidnight/midnight.test.ts:1396` (3) |
| `midnight.test.ts:1420` | rejects collateral withdrawals on a lend that carries a leftover list | 4 | Ported: `TestParityMidnight/midnight.test.ts:1420` (1) |
| `midnight.test.ts:1466` | rejects a fee on $intent.action that carries a leftover referral fee | 4 | Ported: `TestParityMidnight/midnight.test.ts:1466` (2) |
| `midnight.test.ts:1514` | rejects null collateral lists instead of treating them as omitted | 4 | Ported: `TestParityMidnight/midnight.test.ts:1514` (2) |
| `midnight.test.ts:1533` | rejects non-asset and non-unit amounts on direct withdraw | 4 | Ported: `TestParityMidnight/midnight.test.ts:1533` (1) |
| `midnight.test.ts:1544` | checks explicit guards against the primary target for $intent.action | 4 | Ported: `TestParityMidnight/midnight.test.ts:1544` (6) |
| `midnight.test.ts:1570` | rejects a lend whose pull exceeds the request's maximum assets | 4 | Ported: `TestParityMidnight/midnight.test.ts:1570` (1) |
| `midnight.test.ts:1593` | rejects a units-target borrow that weakens a caller-specified minimum receipt | 4 | Ported: `TestParityMidnight/midnight.test.ts:1593` (2) |
| `midnight.test.ts:1628` | requires the owner and receiver even for all withdrawals | 4 | Ported: `TestParityMidnight/midnight.test.ts:1628` (3) |
| `midnight.test.ts:1657` | rejects zero encoded units for all-mode $intent.action | 4 | Ported: `TestParityMidnight/midnight.test.ts:1657` (4) |
| `midnight.test.ts:1682` | rejects a zero all-mode leg in a core collateral withdrawal | 4 | Ported: `TestParityMidnight/midnight.test.ts:1682` (2) |
| `midnight.test.ts:1723` | rejects a reordered collateral list when checking the market hash | 4 | Ported: `TestParityMidnight/midnight.test.ts:1723` (1) |
| `midnight.test.ts:1749` | decodes all multicall legs and rejects a malformed leg | 4 | Ported: `TestParityMidnight/midnight.test.ts:1749` (2) |
| `midnight.test.ts:1765` | rejects a core collateral withdrawal with invalid $change | 4 | Ported: `TestParityMidnight/midnight.test.ts:1765` (4) |
| `midnight.test.ts:1937` | verifies native and auto-funded bundle supply with optional prerequisites | 4 | Ported: `TestParityMidnight/midnight.test.ts:1937` (2) |
| `midnight.test.ts:1992` | still accepts direct core supplyCollateral when funding and expires_at are set | 4 | Ported: `TestParityMidnight/midnight.test.ts:1992` (4) |
| `midnight.test.ts:2009` | rejects non-empty $label in midnightBundlesV2CancelAndMake | 4 | Ported: `TestParityMidnight/midnight.test.ts:2009` (17) |
| `midnight.test.ts:2065` | rejects zero deadline, zero value, budget overrun, non-wNative collateral, and unauthorized funding | 4 | Ported: `TestParityMidnight/midnight.test.ts:2065` (11) |
| `midnight.test.ts:2151` | rejects tampered prerequisites on native supply_collateral | 4 | Ported: `TestParityMidnight/midnight.test.ts:2151` (4) |
| `midnight.test.ts:2214` | rejects native value when the intent has no funding | 4 | Ported: `TestParityMidnight/midnight.test.ts:2214` (1) |
| `midnight.test.ts:2224` | rejects a MidnightBundlesV2 function outside the take rules | 4 | Ported: `TestParityMidnight/midnight.test.ts:2224` (1) |
| `midnightMakers.test.ts:363` | default: accepts the Actions API %s fixture | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:363` (6) |
| `midnightMakers.test.ts:377` | behavior: accepts an SDK-built $action $type publication | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:377` (8) |
| `midnightMakers.test.ts:389` | behavior: accepts collateral supplied with native funding on make_borrow | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:389` (1) |
| `midnightMakers.test.ts:398` | behavior: verifies a variable-rate funded make_lend | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:398` (2) |
| `midnightMakers.test.ts:405` | error: variable-rate make_lend with $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:405` (3) |
| `midnightMakers.test.ts:439` | behavior: variable-rate make_lend offers carry an unbounded asset cap | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:439` (1) |
| `midnightMakers.test.ts:452` | error: rejects a callback salt hashed over the published asset caps | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:452` (1) |
| `midnightMakers.test.ts:462` | error: rejects a variable-rate make_lend with $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:462` (2) |
| `midnightMakers.test.ts:478` | error: rejects variable-rate offers capped at the funded amount | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:478` (1) |
| `midnightMakers.test.ts:486` | error: rejects variable-rate offers without the derived callback | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:486` (1) |
| `midnightMakers.test.ts:495` | error: rejects Blue parking without a variable-rate funding source | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:495` (1) |
| `midnightMakers.test.ts:505` | error: rejects a wallet approval to Midnight on a variable-rate make_lend | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:505` (1) |
| `midnightMakers.test.ts:520` | error: rejects an offer with $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:520` (10) |
| `midnightMakers.test.ts:584` | error: rejects a sell offer paying another receiver | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:584` (1) |
| `midnightMakers.test.ts:592` | error: rejects a rate leaf committing another rate | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:592` (1) |
| `midnightMakers.test.ts:607` | error: rejects a restricted taker | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:607` (1) |
| `midnightMakers.test.ts:615` | error: rejects a hidden extra offer before decoding it | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:615` (1) |
| `midnightMakers.test.ts:626` | error: rejects a payload with fewer offers than entries | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:626` (1) |
| `midnightMakers.test.ts:644` | error: CalldataUnsupportedError for an unknown funding source | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:644` (1) |
| `midnightMakers.test.ts:662` | error: rejects a root that does not commit to the payload | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:662` (1) |
| `midnightMakers.test.ts:674` | error: CalldataDecodeError on $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:674` (3) |
| `midnightMakers.test.ts:693` | error: rejects a publication with $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:693` (6) |
| `midnightMakers.test.ts:740` | error: rejects a publication sent to Midnight directly | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:740` (1) |
| `midnightMakers.test.ts:751` | error: rejects a mismatched amount unit | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:751` (1) |
| `midnightMakers.test.ts:764` | error: rejects a loan-token approval $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:764` (3) |
| `midnightMakers.test.ts:806` | error: rejects a loan-token approval on make_borrow | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:806` (1) |
| `midnightMakers.test.ts:822` | error: rejects collateral on a request without collateral_supplies | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:822` (1) |
| `midnightMakers.test.ts:836` | error: rejects native value above the collateral amount | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:836` (1) |
| `midnightMakers.test.ts:851` | error: rejects a rate request entry without rate_wad | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:851` (1) |
| `midnightMakers.test.ts:871` | error: CalldataDecodeError on a payload that inflates past the size cap | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:871` (1) |
| `midnightMakers.test.ts:895` | error: rejects a non-object offer entry | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:895` (1) |
| `midnightMakers.test.ts:916` | error: rejects an unsorted collateral tuple on make_borrow | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:916` (2) |
| `midnightMakers.test.ts:944` | behavior: every MidnightBundlesV2 chain can derive the BlueBuyCallback | 5 | Mapped: `TestMidnightBundleCallbackDeployments` |
| `midnightMakers.test.ts:956` | behavior: accepts a rate entry without a tick | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:956` (1) |
| `midnightMakers.test.ts:971` | error: rejects an unknown offers type | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:971` (1) |
| `midnightMakers.test.ts:986` | error: rejects a proof sibling that does not match the activated root | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:986` (1) |
| `midnightMakers.test.ts:1013` | error: rejects a variable-rate make_lend that parks $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1013` (2) |
| `midnightMakers.test.ts:1037` | error: rejects payload items whose ratifier data cannot rebuild the tree | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1037` (1) |
| `midnightMakers.test.ts:1058` | error: rejects a collateral market whose id cannot be computed | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1058` (1) |
| `midnightMakers.test.ts:1080` | error: rejects a collateral market on $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1080` (3) |
| `midnightMakers.test.ts:1102` | error: rejects native value without wrapped-native collateral | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1102` (2) |
| `midnightMakers.test.ts:1124` | error: rejects a Blue market whose loan token differs from the offers' | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1124` (1) |
| `midnightMakers.test.ts:1158` | default | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1158` (1) |
| `midnightMakers.test.ts:1163` | error: rejects $mutation | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1163` (3) |
| `midnightMakers.test.ts:1190` | error: rejects native value on a non-wrapped-native loan token | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1190` (1) |
| `midnightMakers.test.ts:1205` | error: rejects native value above the funding budget | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1205` (1) |
| `midnightMakers.test.ts:1219` | error: rejects another MidnightBundlesV2 function | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1219` (1) |
| `midnightMakers.test.ts:1251` | error: rejects a price entry without a tick | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1251` (1) |
| `midnightMakers.test.ts:1271` | error: rejects grouped offers that mix loan tokens | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1271` (1) |
| `midnightMakers.test.ts:1308` | error: rejects a sparse offer entry list | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1308` (1) |
| `midnightMakers.test.ts:1325` | error: rejects a native-funded variable-rate approval that covers only the ERC-20 part | 5 | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1325` (1) |
| `midnightOffers.test.ts:72` | verifies %s | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:72` (6) |
| `midnightOffers.test.ts:79` | checks the group, market, amount and optional maker against the request | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:79` (6) |
| `midnightOffers.test.ts:107` | rejects lowering the encoded min_assets floor on a borrow take | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:107` (2) |
| `midnightOffers.test.ts:134` | rejects raising the encoded max_assets cap on a lend take | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:134` (2) |
| `midnightOffers.test.ts:169` | checks the group inside every fill | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:169` (1) |
| `midnightOffers.test.ts:199` | rejects $mutation in the same group with maker omitted | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:199` (2) |
| `midnightOffers.test.ts:262` | rejects a take with a rate guard that cannot be verified locally | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:262` (1) |
| `midnightOffers.test.ts:272` | rejects wrong-side and unknown guards on $0.intent.action | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:272` (6) |
| `midnightOffers.test.ts:291` | checks the cancel group, owner, amount and nested calldata | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:291` (5) |
| `midnightOffers.test.ts:336` | rejects invalid cancellation groups ($group) | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:336` (6) |
| `midnightOffers.test.ts:377` | rejects an empty batch of cancellations | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:377` (1) |
| `midnightOffers.test.ts:398` | rejects a non-cancellation call on the Midnight contract | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:398` (1) |
| `midnightOffers.test.ts:420` | checks a funding withdrawal against the backend's direct Blue withdrawal shape | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:420` (8) |
| `midnightOffers.test.ts:450` | rejects a different Blue selector for withdrawing funding | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:450` (1) |
| `midnightOffers.test.ts:466` | rejects invalid funding address %s | 5 | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:466` (2) |
| `midnightOffersSdk.test.ts:60` | rejects a group value that cannot be converted to a regex input | 5 | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:60` (1) |
| `midnightOffersSdk.test.ts:79` | rejects a single take fill with a different $field | 5 | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:79` (4) |
| `midnightOffersSdk.test.ts:147` | rejects the collateral take action without collateral supplies | 5 | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:147` (2) |
| `midnightOffersSdk.test.ts:171` | verifies a paid $intent.action and rejects a changed fee or recipient | 5 | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:171` (6) |
| `midnightOffersSdk.test.ts:317` | verifies SDK-built $intent.action and rejects modified parameters | 5 | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:317` (44) |
| `midnightSdk.test.ts:181` | rejects a fill from a different market in an SDK-built Midnight borrow | 4 | Ported: `TestParityMidnight/midnightSdk.test.ts:181` (1) |
| `midnightSdk.test.ts:236` | rejects reduceOnly=$reduceOnly for $action | 4 | Ported: `TestParityMidnight/midnightSdk.test.ts:236` (2) |
| `midnightSdk.test.ts:270` | verifies an SDK-built Midnight withdrawal with a deadline inside the borrow cutoff | 4 | Ported: `TestParityMidnight/midnightSdk.test.ts:270` (1) |
| `midnightSdk.test.ts:325` | verifies SDK-built $intent.action and rejects modified parameters | 4 | Ported: `TestParityMidnight/midnightSdk.test.ts:325` (69) |
| `midnightSdk.test.ts:389` | verifies SDK-built native midnight.supply_collateral and rejects modified parameters | 4 | Ported: `TestParityMidnight/midnightSdk.test.ts:389` (12) |
| `vaultSdk.test.ts:78` | binds %s approvals to the requested asset | 2 | Ported: `TestParityVault/vaultSdk.test.ts:78` (12) |
| `vaultSdk.test.ts:179` | verifies a vault deposit with an SDK-encoded ERC-2612 permit | 2 | Ported: `TestParityVault/vaultSdk.test.ts:179` (1) |
| `vaultSdk.test.ts:199` | checks that a %s vault redemption's permit or approval covers the encoded shares | 2 | Ported: `TestParityVault/vaultSdk.test.ts:199` (12) |
| `vaultSdk.test.ts:343` | rejects a nonzero share amount on an exact-asset Vault withdrawal | 2 | Ported: `TestParityVault/vaultSdk.test.ts:343` (1) |
| `vaultSdk.test.ts:365` | rejects a zero requested Vault withdrawal in %s using the opposite slot | 2 | Ported: `TestParityVault/vaultSdk.test.ts:365` (2) |
| `vaultSdk.test.ts:399` | rejects a zero requested Vault withdrawal in %s with both encoded amounts zero | 2 | Ported: `TestParityVault/vaultSdk.test.ts:399` (4) |
| `vaultSdk.test.ts:444` | rejects a deposit whose requested and encoded assets are both zero | 2 | Ported: `TestParityVault/vaultSdk.test.ts:444` (1) |
| `vaultSdk.test.ts:470` | rejects a signed zero share permit for $intent.action | 2 | Ported: `TestParityVault/vaultSdk.test.ts:470` (4) |
| `vaultSdk.test.ts:524` | rejects a second encoded market on an in-kind redemption | 2 | Ported: `TestParityVault/vaultSdk.test.ts:524` (2) |
| `vaultSdk.test.ts:547` | rejects an unsigned nonzero share permit alongside a Vault approval | 2 | Ported: `TestParityVault/vaultSdk.test.ts:547` (2) |
| `vaultSdk.test.ts:581` | rejects the wrong Vault bundle selector for $current.intent.action | 2 | Ported: `TestParityVault/vaultSdk.test.ts:581` (4) |
| `vaultSdk.test.ts:603` | rejects disabled share-price ceilings for $intent.action | 2 | Ported: `TestParityVault/vaultSdk.test.ts:603` (12) |
| `vaultSdk.test.ts:636` | rejects a zero share-price floor for exact-asset force-withdraw | 2 | Ported: `TestParityVault/vaultSdk.test.ts:636` (4) |
| `vaultSdk.test.ts:665` | rejects a signed zero share permit $mode | 2 | Ported: `TestParityVault/vaultSdk.test.ts:665` (3) |
| `vaultSdk.test.ts:726` | rejects a deposit fee above the requested rate but within max_fee_bps | 2 | Ported: `TestParityVault/vaultSdk.test.ts:726` (2) |
| `vaultSdk.test.ts:738` | verifies SDK-built $intent.action and rejects modified parameters | 2 | Ported: `TestParityVault/vaultSdk.test.ts:738` (72) |
| `verifyCalldata.test.ts:40` | verifies %s and rejects another vault | 2 | Mapped: `TestVaultVectors` |
| `verifyCalldata.test.ts:53` | rejects non-string action $action without coercing it | 2 | JS-only: Go requires a string action in a typed intent; JavaScript coercion does not apply. |
| `verifyCalldata.test.ts:68` | rejects a non-asset unit on $intent.action even when the value matches | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:68` (4) |
| `verifyCalldata.test.ts:86` | rejects invalid call metadata %o | 2 | Mapped: `TestCalldataCallJSON` |
| `verifyCalldata.test.ts:96` | rejects a non-array call list %s | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:96` (3) |
| `verifyCalldata.test.ts:106` | rejects invalid withdrawal amount %o | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:106` (2) |
| `verifyCalldata.test.ts:117` | rejects malformed call entry %s with a typed error | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:117` (3) |
| `verifyCalldata.test.ts:130` | resolves the contract on the intended chain | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:130` (3) |
| `verifyCalldata.test.ts:142` | rejects invalid or unsupported chain ID $chain_id | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:142` (2) |
| `verifyCalldata.test.ts:161` | rejects a malformed or zero account: %s | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:161` (2) |
| `verifyCalldata.test.ts:175` | rejects a malformed or zero approval address: %s | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:175` (2) |
| `verifyCalldata.test.ts:191` | rejects a malformed vault before checking the call list | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:191` (1) |
| `verifyCalldata.test.ts:202` | rejects zero vault even when the intent and calldata agree | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:202` (1) |
| `verifyCalldata.test.ts:228` | rejects an invalid fee cap before checking the call list: %s | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:228` (3) |
| `verifyCalldata.test.ts:242` | checks the calldata rather than kind | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:242` (5) |
| `verifyCalldata.test.ts:268` | checks the assets and native value | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:268` (2) |
| `verifyCalldata.test.ts:280` | requires the original request to authorize the full native deposit value | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:280` (6) |
| `verifyCalldata.test.ts:326` | rejects a partial native value below the authorized full amount | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:326` (2) |
| `verifyCalldata.test.ts:351` | checks the embedded deposit permit encoding without verifying the signature | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:351` (11) |
| `verifyCalldata.test.ts:453` | rejects the contract's invalid 100% referral fee even at the maximum caller cap | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:453` (1) |
| `verifyCalldata.test.ts:477` | caps the referral fee and checks its destination | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:477` (2) |
| `verifyCalldata.test.ts:493` | requires an approval to the deposit bundle that covers the deposit | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:493` (6) |
| `verifyCalldata.test.ts:532` | checks both legs of a deposit approval reset | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:532` (5) |
| `verifyCalldata.test.ts:580` | binds the approval to the vault share token and the exit target for $intent.action | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:580` (9) |
| `verifyCalldata.test.ts:611` | requires the account to receive any referral fee on an all withdrawal | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:611` (2) |
| `verifyCalldata.test.ts:641` | checks recipients for nested calls without comparing an all-mode share count | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:641` (4) |
| `verifyCalldata.test.ts:687` | verifies SDK-built mixed adapter data and rejects a repeated empty route | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:687` (4) |
| `verifyCalldata.test.ts:737` | rejects a force-redeem leg on behalf of a different account | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:737` (2) |
| `verifyCalldata.test.ts:788` | rejects a native value on a force redemption | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:788` (1) |
| `verifyCalldata.test.ts:801` | rejects a force-redemption multicall without a deallocation | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:801` (1) |
| `verifyCalldata.test.ts:824` | rejects a force redemption with the wrong %s selector | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:824` (3) |
| `verifyCalldata.test.ts:863` | rejects invalid force-deallocation %s | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:863` (3) |
| `verifyCalldata.test.ts:914` | checks the market in an in-kind redemption | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:914` (2) |
| `verifyCalldata.test.ts:931` | reports a missing withdrawal amount as an amount.unit error | 2 | Ported: `TestParityVault/verifyCalldata.test.ts:931` (1) |
| `verifyCalldata.test.ts:948` | requires the action-specific intent fields | 2 | JS-only: TypeScript compile-time union and required-property assertions do not apply to Go's struct API. |
| `verifyCalldata.test.ts:958` | imports morpho-sdk through the ABI subpath only | 2 | JS-only: The JavaScript ABI subpath import restriction does not apply to the Go module. |

# TypeScript test parity

Reference: the source of `@morpho-org/calldata-verifier@0.9.0`,
`c0a02155c1c1f71937589cc286949794d932831d`.

All **402 declarations** are accounted for: **26 mapped** to Go
tests, **365 ported** as **2503 distinct verifier inputs**, and **11 JS-only**.
A declaration using `it.each` or `test.each` may expand to multiple tests. The
parenthesized counts below are distinct verifier inputs per ported declaration.

The eight `ts-parity-*.json` files were recorded by running the pinned suite with a
test-only wrapper around `verifyCalldata`. They preserve the inputs, decoded call
trees and ABI arguments, or the reported error class, field and call ID. The Go
replay normalizes ABI integers to decimal strings, hex to lowercase, and tuple
field names to lowercase so it compares values rather than language types. If an
input cannot enter the typed API, the replay checks that Go's JSON decoder
rejects it instead. Long repeated fixture strings are stored once per file and
referenced by `$p<N>` (a zero-based index into `strings`). Go tests require no
TypeScript checkout, JavaScript runtime, or network access.
See [regeneration instructions](parity-generation.md) when updating the pin.

| TypeScript source | Declaration | Go counterpart |
| --- | --- | --- |
| `actionProof.test.ts:135` | rejects b64=%j without crit | Ported: `TestParityProof/actionProof.test.ts:135` (4) |
| `actionProof.test.ts:150` | rejects invalid proof JWK $field | Ported: `TestParityProof/actionProof.test.ts:150` (9) |
| `actionProof.test.ts:175` | rejects a string-coercible JWK %s | Ported: `TestParityProof/actionProof.test.ts:175` (2) |
| `actionProof.test.ts:186` | rejects invalid proof header $field | Ported: `TestParityProof/actionProof.test.ts:186` (8) |
| `actionProof.test.ts:209` | rejects an independently signed invalid $field claim | Ported: `TestParityProof/actionProof.test.ts:209` (5) |
| `actionProof.test.ts:234` | rejects $field | Ported: `TestParityProof/actionProof.test.ts:234` (7) |
| `actionProof.test.ts:263` | rejects a correctly signed response whose data is not an object | Ported: `TestParityProof/actionProof.test.ts:263` (1) |
| `actionProof.test.ts:275` | rejects the signed exchange with an invalid $field | Ported: `TestParityProof/actionProof.test.ts:275` (3) |
| `actionProof.test.ts:315` | rejects a signed null $claim | Ported: `TestParityProof/actionProof.test.ts:315` (2) |
| `actionProof.test.ts:326` | rejects a caller-supplied infinite verification time | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:337` | rejects a finite verification time outside the supported date range | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:348` | rejects a signed negative not-before date outside the numeric range | Ported: `TestParityProof/actionProof.test.ts:348` (1) |
| `actionProof.test.ts:358` | rejects a mismatch in the signed request method alone | Ported: `TestParityProof/actionProof.test.ts:358` (1) |
| `actionProof.test.ts:371` | requires %s body bytes, not an array | JS-only: The Go proof fields are byte slices; JS arrays are a distinct runtime type. |
| `actionProof.test.ts:383` | accepts a cross-realm Uint8Array as the %s body | JS-only: JavaScript realm identity does not apply to Go byte slices. |
| `actionProof.test.ts:401` | rejects a %s body with the wrong byte view (%p) | JS-only: JS byte-view branding and Symbol.toStringTag are not Go input types. |
| `actionProof.test.ts:425` | rejects caller-provided array-like calls even when all fields match | JS-only: Array-like objects cannot be passed as a Go slice of calls. The signed-response variant is replayed separately. |
| `actionProof.test.ts:434` | rejects signed array-like calls even when all fields match | Ported: `TestParityProof/actionProof.test.ts:434` (1) |
| `actionProof.test.ts:445` | wraps a malformed base64url quantum in a typed proof error | Ported: `TestParityProof/actionProof.test.ts:445` (1) |
| `actionProof.test.ts:454` | rejects extra unsigned calls even when every signed call matches | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:464` | $name | Mapped: `TestActionProofVectors` |
| `actionProof.test.ts:485` | rejects a proof with a different expected issuer | Ported: `TestParityProof/actionProof.test.ts:485` (1) |
| `actionProof.test.ts:494` | only prepared successful approvals allow calls to execute | Mapped: `TestActionProofVectors` |
| `actionProof.test.ts:508` | rejects a proof without a caller-supplied verification time | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:519` | returns the same decoded calls as the synchronous two-argument path | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:527` | still checks calls statically after authenticating them | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:538` | rejects a byte change that leaves the parsed response identical | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:553` | rejects a change to only response.$field | Ported: `TestParityProof/actionProof.test.ts:553` (2) |
| `actionProof.test.ts:570` | rejects a change to only request.contentType | Ported: `TestParityProof/actionProof.test.ts:570` (1) |
| `actionProof.test.ts:587` | hashes and parses a single response body snapshot | JS-only: The Go proof body is a field on a value struct, not a JavaScript getter. |
| `actionProof.test.ts:602` | parses the authenticated copy after the original response buffer changes | JS-only: The JS test uses a mocked SHA call to mutate the caller's buffer mid-verification. Go clones the body before hashing and parsing; concurrent mutation is a data race. |
| `actionProof.test.ts:625` | rejects a call with a different %s | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:641` | rejects reordered or missing calls | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:654` | rejects a different chain | Mapped: `TestActionProofBinding` |
| `actionProof.test.ts:668` | rejects a correctly signed prepared response without a chain ID | Ported: `TestParityProof/actionProof.test.ts:668` (1) |
| `blue.test.ts:33` | verifies %s and rejects a different market | Mapped: `TestBlueVectors` |
| `blue.test.ts:49` | checks the amount, fees, and allowed approval spender | Ported: `TestParityBlue/blue.test.ts:49` (7) |
| `blue.test.ts:92` | rejects a Blue fee above the requested rate but within max_fee_bps | Ported: `TestParityBlue/blue.test.ts:92` (2) |
| `blue.test.ts:100` | rejects a fee over the caller cap on $intent.action | Ported: `TestParityBlue/blue.test.ts:100` (4) |
| `blue.test.ts:113` | rejects a Blue withdrawal selector for a supply | Ported: `TestParityBlue/blue.test.ts:113` (1) |
| `blue.test.ts:129` | rejects a non-string Blue market with a typed error | Ported: `TestParityBlue/blue.test.ts:129` (1) |
| `blue.test.ts:142` | rejects a zero encoded Blue supply even if the requested amount is zero | Ported: `TestParityBlue/blue.test.ts:142` (1) |
| `blue.test.ts:166` | rejects unknown units on fixed-asset and position amounts | Ported: `TestParityBlue/blue.test.ts:166` (2) |
| `blue.test.ts:184` | requires authorization for native Blue supply | Ported: `TestParityBlue/blue.test.ts:184` (6) |
| `blue.test.ts:248` | rejects a missing amount on $intent.action | Ported: `TestParityBlue/blue.test.ts:248` (2) |
| `blue.test.ts:258` | rejects native Blue funding with an embedded ERC-2612 permit | Ported: `TestParityBlue/blue.test.ts:258` (2) |
| `blue.test.ts:294` | rejects unauthorized or duplicated delegation | Ported: `TestParityBlue/blue.test.ts:294` (2) |
| `blue.test.ts:313` | rejects Blue authorization with invalid %s | Ported: `TestParityBlue/blue.test.ts:313` (3) |
| `blue.test.ts:348` | requires a zero approval to be followed by a positive approval | Ported: `TestParityBlue/blue.test.ts:348` (5) |
| `blue.test.ts:387` | rejects unnecessary Blue authorization on a repay without collateral changes | Ported: `TestParityBlue/blue.test.ts:387` (1) |
| `blue.test.ts:399` | rejects an approval when Blue calldata does not pull tokens | Ported: `TestParityBlue/blue.test.ts:399` (1) |
| `blue.test.ts:411` | rejects native value when a Blue borrow does not pull collateral | Ported: `TestParityBlue/blue.test.ts:411` (2) |
| `blue.test.ts:436` | rejects zero exact amounts that match the unused calldata slot | Ported: `TestParityBlue/blue.test.ts:436` (2) |
| `blue.test.ts:450` | rejects an exact withdraw with a $rule | Ported: `TestParityBlue/blue.test.ts:450` (2) |
| `blue.test.ts:477` | distinguishes repay-all from an exact share repay | Ported: `TestParityBlue/blue.test.ts:477` (1) |
| `blue.test.ts:487` | rejects a larger maxRepayAssets on an exact-assets repay | Ported: `TestParityBlue/blue.test.ts:487` (2) |
| `blue.test.ts:509` | rounds down the referral fee when checking an exact-assets repay cap | Ported: `TestParityBlue/blue.test.ts:509` (3) |
| `blue.test.ts:560` | rejects malformed embedded Morpho authorization signatures | Ported: `TestParityBlue/blue.test.ts:560` (4) |
| `blue.test.ts:589` | rejects a standalone authorization before an embedded authorization | Ported: `TestParityBlue/blue.test.ts:589` (3) |
| `blue.test.ts:622` | rejects an altered refinance destination | Ported: `TestParityBlue/blue.test.ts:622` (1) |
| `blue.test.ts:629` | requires the liquidation buffer for $intent.action | Ported: `TestParityBlue/blue.test.ts:629` (3) |
| `blue.test.ts:692` | checks embedded funding permit kinds and ABI payloads | Ported: `TestParityBlue/blue.test.ts:692` (7) |
| `blue.test.ts:740` | accepts distinct idle and market sources, and rejects invalid reallocations | Ported: `TestParityBlue/blue.test.ts:740` (23) |
| `blue.test.ts:852` | checks both legs when a borrow or repay includes collateral | Ported: `TestParityBlue/blue.test.ts:852` (2) |
| `blue.test.ts:864` | rejects an unexpected $changed on a Blue collateral supply | Ported: `TestParityBlue/blue.test.ts:864` (5) |
| `blue.test.ts:919` | rejects unexpected $changed in a Blue borrow with no supply | Ported: `TestParityBlue/blue.test.ts:919` (2) |
| `blue.test.ts:948` | rejects unexpected $changed in a Blue repay with no withdrawal | Ported: `TestParityBlue/blue.test.ts:948` (2) |
| `blue.test.ts:985` | enforces the encoded penalty cap for $intent.action | Ported: `TestParityBlue/blue.test.ts:985` (9) |
| `blue.test.ts:1046` | rejects a zero-asset reallocation in $intent.action | Ported: `TestParityBlue/blue.test.ts:1046` (2) |
| `blue.test.ts:1103` | rejects encoded repayment %s for a Blue collateral-only withdrawal | Ported: `TestParityBlue/blue.test.ts:1103` (5) |
| `blue.test.ts:1145` | rejects a zero maximum in an all-mode Blue repay | Ported: `TestParityBlue/blue.test.ts:1145` (2) |
| `blue.test.ts:1170` | does not allow an all-withdrawal fee to pay another account | Ported: `TestParityBlue/blue.test.ts:1170` (1) |
| `blue.test.ts:1177` | does not allow a repay-only call to withdraw collateral | Ported: `TestParityBlue/blue.test.ts:1177` (1) |
| `blueSdk.test.ts:64` | requires the Base bundle for a Base Blue supply | Ported: `TestParityBlue/blueSdk.test.ts:64` (2) |
| `blueSdk.test.ts:86` | verifies an ERC-2612 permit encoded by the Blue supply builder | Ported: `TestParityBlue/blueSdk.test.ts:86` (1) |
| `blueSdk.test.ts:128` | verifies an SDK-built Blue withdraw in all mode and rejects $pair | Ported: `TestParityBlue/blueSdk.test.ts:128` (3) |
| `blueSdk.test.ts:157` | verifies an SDK-built Blue repay in all mode and rejects $pair | Ported: `TestParityBlue/blueSdk.test.ts:157` (4) |
| `blueSdk.test.ts:193` | rejects changing only the shares on an SDK-built exact-share repay | Ported: `TestParityBlue/blueSdk.test.ts:193` (2) |
| `blueSdk.test.ts:229` | verifies an SDK-built Blue withdraw with an idle reallocation and rejects a tampered one | Ported: `TestParityBlue/blueSdk.test.ts:229` (3) |
| `blueSdk.test.ts:361` | verifies SDK-built $intent.action and rejects modified parameters | Ported: `TestParityBlue/blueSdk.test.ts:361` (57) |
| `blueSdk.test.ts:402` | accepts a signed maxLtv up to the safe LTV over the execution buffer and rejects one above it | Ported: `TestParityBlue/blueSdk.test.ts:402` (4) |
| `checks.test.ts:28` | rejects %s as an unsigned decimal amount | Mapped: `TestCheckNumericBounds` |
| `checks.test.ts:41` | rejects invalid referral bps %j with a zero encoded fee | Mapped: `TestCheckNumericBounds` |
| `checks.test.ts:64` | rejects ETH sent to a token approval | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:73` | rejects a token transfer in place of an approval | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:87` | rejects trailing bytes only in nested calldata | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:100` | rejects calldata with %s | Mapped: `TestApprovalAndCanonicalEncoding` |
| `checks.test.ts:113` | rejects an odd hex suffix even when the decoded arguments are unchanged | Mapped: `TestApprovalAndCanonicalEncoding` |
| `leverage.swapFee.test.ts:144` | default: accepts the SDK-built call with the fee the intent names | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:144` (4) |
| `leverage.swapFee.test.ts:148` | behavior: still accepts the SDK-built call without a fee | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:148` (4) |
| `leverage.swapFee.test.ts:152` | [INV-14] error: refuses a call paying a third party the intent does not name | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:152` (4) |
| `leverage.swapFee.test.ts:156` | error: CalldataFeeError when the intent names a fee the call does not pay | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:156` (4) |
| `leverage.swapFee.test.ts:160` | error: CalldataFeeError when the call pays another recipient than the intent's | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:160` (4) |
| `leverage.swapFee.test.ts:166` | error: CalldataFeeError when the call pays another rate than the intent's | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:166` (4) |
| `leverage.swapFee.test.ts:174` | error: CalldataFeeError when the intent's amount or token is not the fee the call pays | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:174` (12) |
| `leverage.swapFee.test.ts:197` | behavior: accepts the largest fee, 10% of the swap input | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:197` (1) |
| `leverage.swapFee.test.ts:210` | error: CalldataFeeError on a rate of %s parts per million | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:210` (5) |
| `leverage.swapFee.test.ts:219` | behavior: a `null` fee reads as no fee | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:219` (2) |
| `leverage.swapFee.test.ts:226` | error: CalldataFeeError on %s for the malformed fee %j | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:226` (9) |
| `leverage.swapFee.test.ts:242` | error: CalldataFeeError when the calldata pays more than 10%, whatever the intent names | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:242` (1) |
| `leverage.swapFee.test.ts:252` | error: CalldataFeeError on a fee paid to the zero address | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:252` (1) |
| `leverage.swapFee.test.ts:267` | error: CalldataFeeError on a fee paid to the leverage bundle, whose transfers read as refunds | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:267` (1) |
| `leverage.swapFee.test.ts:275` | [INV-14] error: refuses %s | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:275` (3) |
| `leverage.swapFee.test.ts:296` | error: CalldataFeeError on a second fee to the same recipient | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:296` (1) |
| `leverage.swapFee.test.ts:304` | error: CalldataFeeError when the fee is not right after a pull of the whole swap input | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:304` (2) |
| `leverage.swapFee.test.ts:317` | behavior: a refused fee keeps the morpho-sdk error as its cause | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:317` (1) |
| `leverage.swapFee.test.ts:334` | [INV-14] behavior: verifies a matching 0x fee (integrator fee: %s) | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:334` (10) |
| `leverage.swapFee.test.ts:363` | error: refuses a malformed intent field %s | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:363` (3) |
| `leverage.swapFee.test.ts:373` | [INV-14] verifies a Delever buy-token fee against the independently approved quote | Ported: `TestParityBlueLeverage/leverage.swapFee.test.ts:373` (7) |
| `leverage.test.ts:181` | default: accepts the SDK-built Lever with its approvals and authorization | Ported: `TestParityBlueLeverage/leverage.test.ts:181` (1) |
| `leverage.test.ts:200` | error: CalldataAmountError on an approval of %s above the pull to a custom-registered bundle | Mapped: `TestBlueLeveragePrerequisites` |
| `leverage.test.ts:225` | behavior: accepts one approval covering both pulls | Ported: `TestParityBlueLeverage/leverage.test.ts:225` (1) |
| `leverage.test.ts:231` | error: CalldataAmountError on an approval of %s, one pull only | Ported: `TestParityBlueLeverage/leverage.test.ts:231` (2) |
| `leverage.test.ts:241` | behavior: the shipped bundle may receive an unlimited approval, as the SDK requests | Ported: `TestParityBlueLeverage/leverage.test.ts:241` (1) |
| `leverage.test.ts:252` | behavior: the Lever selector is 0xa4cb68e2 | Mapped: `TestBlueLeverageActions` |
| `leverage.test.ts:256` | behavior: accepts a Lever that wraps native ETH into the chain's wNative | Ported: `TestParityBlueLeverage/leverage.test.ts:256` (1) |
| `leverage.test.ts:266` | behavior: accepts a paid reallocation whose penalty the swap cap absorbs | Ported: `TestParityBlueLeverage/leverage.test.ts:266` (1) |
| `leverage.test.ts:275` | behavior: a Lever without a borrow takes no authorization | Ported: `TestParityBlueLeverage/leverage.test.ts:275` (2) |
| `leverage.test.ts:288` | error: CalldataAmountError when $field is tampered | Ported: `TestParityBlueLeverage/leverage.test.ts:288` (6) |
| `leverage.test.ts:301` | error: CalldataAmountError on a maxUint256 maxLtv | Ported: `TestParityBlueLeverage/leverage.test.ts:301` (1) |
| `leverage.test.ts:307` | behavior: accepts the SDK-built Lever's worst-fill maxLtv well below the cap | Ported: `TestParityBlueLeverage/leverage.test.ts:307` (1) |
| `leverage.test.ts:316` | behavior: accepts a maxLtv at the cap, getSafeLtv(LLTV) over (1 − ε) rounded up, and refuses one above | Ported: `TestParityBlueLeverage/leverage.test.ts:316` (2) |
| `leverage.test.ts:326` | error: CalldataAmountError when the intent's $field is $value | Ported: `TestParityBlueLeverage/leverage.test.ts:326` (3) |
| `leverage.test.ts:339` | error: CalldataTargetError when the market is another one | Ported: `TestParityBlueLeverage/leverage.test.ts:339` (1) |
| `leverage.test.ts:345` | error: CalldataTargetError when the call is not to the registered bundle | Ported: `TestParityBlueLeverage/leverage.test.ts:345` (2) |
| `leverage.test.ts:354` | error: CalldataCallError when the call runs another entry point | Ported: `TestParityBlueLeverage/leverage.test.ts:354` (2) |
| `leverage.test.ts:372` | error: CalldataDecodeError when the calldata does not decode | Ported: `TestParityBlueLeverage/leverage.test.ts:372` (1) |
| `leverage.test.ts:378` | error: CalldataCallError on a reallocation without a borrow | Ported: `TestParityBlueLeverage/leverage.test.ts:378` (1) |
| `leverage.test.ts:389` | error: CalldataCallError on an idle allocation split across two entries to the same vault and adapter | Ported: `TestParityBlueLeverage/leverage.test.ts:389` (2) |
| `leverage.test.ts:402` | error: CalldataFeeError on a reallocation penalty above 1% | Ported: `TestParityBlueLeverage/leverage.test.ts:402` (1) |
| `leverage.test.ts:412` | error: CalldataAmountError when reallocations move more than the borrow | Ported: `TestParityBlueLeverage/leverage.test.ts:412` (1) |
| `leverage.test.ts:421` | error: CalldataAmountError when penaltyAssets is not the reallocations' penalty | Ported: `TestParityBlueLeverage/leverage.test.ts:421` (2) |
| `leverage.test.ts:434` | error: CalldataAmountError on native value without native funding | Ported: `TestParityBlueLeverage/leverage.test.ts:434` (2) |
| `leverage.test.ts:450` | error: CalldataAmountError when the native value exceeds the wNative pull | Ported: `TestParityBlueLeverage/leverage.test.ts:450` (1) |
| `leverage.test.ts:463` | behavior: native value may fund a wNative loan-token pull | Ported: `TestParityBlueLeverage/leverage.test.ts:463` (2) |
| `leverage.test.ts:508` | error: CalldataTargetError on a wrappedNative that is not the chain's wNative, or not zero without value | Ported: `TestParityBlueLeverage/leverage.test.ts:508` (2) |
| `leverage.test.ts:517` | error: CalldataCallError when more calls than a Lever needs are supplied | Ported: `TestParityBlueLeverage/leverage.test.ts:517` (1) |
| `leverage.test.ts:526` | error: refuses a swap with an $name | Ported: `TestParityBlueLeverage/leverage.test.ts:526` (9) |
| `leverage.test.ts:587` | behavior: refused swaps keep the morpho-sdk error as their cause | Ported: `TestParityBlueLeverage/leverage.test.ts:587` (1) |
| `leverage.test.ts:599` | error: CalldataTargetError when the chain has a bundle but no AllowanceHolder | Ported: `TestParityBlueLeverage/leverage.test.ts:599` (1) |
| `leverage.test.ts:620` | error: refuses a Lever with a $name | Ported: `TestParityBlueLeverage/leverage.test.ts:620` (12) |
| `leverage.test.ts:710` | error: CalldataCallError when Morpho is called with anything but setAuthorization | Ported: `TestParityBlueLeverage/leverage.test.ts:710` (1) |
| `leverage.test.ts:728` | default: accepts the SDK-built Delever with its authorization | Ported: `TestParityBlueLeverage/leverage.test.ts:728` (1) |
| `leverage.test.ts:736` | error: CalldataAmountError when $field is tampered | Ported: `TestParityBlueLeverage/leverage.test.ts:736` (4) |
| `leverage.test.ts:747` | error: CalldataAmountError on a maxUint256 maxLtv even when the intent requests it | Ported: `TestParityBlueLeverage/leverage.test.ts:747` (1) |
| `leverage.test.ts:755` | behavior: accepts an SDK-built Delever of a position past the LLTV whose signed maxLtv reaches the LLTV | Ported: `TestParityBlueLeverage/leverage.test.ts:755` (1) |
| `leverage.test.ts:770` | error: CalldataAmountError when the intent's %s is zero | Ported: `TestParityBlueLeverage/leverage.test.ts:770` (2) |
| `leverage.test.ts:779` | error: CalldataAmountError on native value | Ported: `TestParityBlueLeverage/leverage.test.ts:779` (1) |
| `leverage.test.ts:785` | error: CalldataCallError on an approval, since a Delever pulls nothing | Ported: `TestParityBlueLeverage/leverage.test.ts:785` (1) |
| `leverage.test.ts:791` | error: CalldataAmountError when the Settler floor is below minRepayAssets | Ported: `TestParityBlueLeverage/leverage.test.ts:791` (1) |
| `leverage.test.ts:824` | default: accepts the SDK-built exact-output Delever with its authorization | Ported: `TestParityBlueLeverage/leverage.test.ts:824` (1) |
| `leverage.test.ts:842` | error: CalldataAmountError when the intent's $field differs from the signed bound | Ported: `TestParityBlueLeverage/leverage.test.ts:842` (3) |
| `leverage.test.ts:855` | error: CalldataAmountError when the signed $field is tampered | Ported: `TestParityBlueLeverage/leverage.test.ts:855` (2) |
| `leverage.test.ts:867` | error: CalldataAmountError when the signed maxCollateralToSell exceeds the encoded AllowanceHolder pull | Ported: `TestParityBlueLeverage/leverage.test.ts:867` (1) |
| `leverage.test.ts:875` | error: CalldataAmountError when the encoded AllowanceHolder pull exceeds the signed maxCollateralToSell | Ported: `TestParityBlueLeverage/leverage.test.ts:875` (1) |
| `leverage.test.ts:885` | error: CalldataAmountError when the Settler buys less than the signed minRepayAssets | Ported: `TestParityBlueLeverage/leverage.test.ts:885` (1) |
| `leverage.test.ts:897` | default: accepts the SDK-built Close with its authorization | Ported: `TestParityBlueLeverage/leverage.test.ts:897` (1) |
| `leverage.test.ts:901` | error: CalldataAmountError when $field is tampered | Ported: `TestParityBlueLeverage/leverage.test.ts:901` (3) |
| `leverage.test.ts:911` | error: [LeverageCloseWithoutDebtError] CalldataAmountError on a Close without debt, whose floor is zero | Ported: `TestParityBlueLeverage/leverage.test.ts:911` (1) |
| `leverage.test.ts:926` | error: CalldataAmountError on a zero collateral cap | Ported: `TestParityBlueLeverage/leverage.test.ts:926` (1) |
| `leverage.test.ts:932` | error: CalldataTargetError when the swap sells the loan token | Ported: `TestParityBlueLeverage/leverage.test.ts:932` (1) |
| `leverage.test.ts:944` | error: CalldataAmountError on native value | Ported: `TestParityBlueLeverage/leverage.test.ts:944` (1) |
| `leverageRecordedRoutes.test.ts:367` | default: accepts an SDK-built Lever over the recorded WETH to wstETH route | Ported: `TestParityBlueLeverage/leverageRecordedRoutes.test.ts:367` (1) |
| `leverageRecordedRoutes.test.ts:371` | behavior: accepts the same Lever funding its WETH pull with native ETH | Ported: `TestParityBlueLeverage/leverageRecordedRoutes.test.ts:371` (1) |
| `leverageRecordedRoutes.test.ts:385` | default: accepts an SDK-built Delever over the recorded WETH to USDC route | Ported: `TestParityBlueLeverage/leverageRecordedRoutes.test.ts:385` (1) |
| `leverageRecordedRoutes.test.ts:389` | default: accepts an SDK-built exact-output Delever over the recorded exact-output WETH to USDC route | Ported: `TestParityBlueLeverage/leverageRecordedRoutes.test.ts:389` (1) |
| `leverageRecordedRoutes.test.ts:393` | default: accepts an SDK-built Close over the recorded exact-output WETH to USDC route | Ported: `TestParityBlueLeverage/leverageRecordedRoutes.test.ts:393` (1) |
| `leverageRecordedRoutes.test.ts:397` | error: refuses a $name whose route pulls another amount than it signs | Ported: `TestParityBlueLeverage/leverageRecordedRoutes.test.ts:397` (4) |
| `midnight.test.ts:36` | rejects all mode and unknown units on collateral supplies | Ported: `TestParityMidnight/midnight.test.ts:36` (2) |
| `midnight.test.ts:51` | verifies %s and rejects another market | Mapped: `TestMidnightMarketVectors` |
| `midnight.test.ts:61` | rejects a $intent.action deadline less than two hours before maturity | Ported: `TestParityMidnight/midnight.test.ts:61` (4) |
| `midnight.test.ts:102` | rejects different amounts and fees | Ported: `TestParityMidnight/midnight.test.ts:102` (2) |
| `midnight.test.ts:110` | rejects $fixture.intent.action with the wrong repay type | Ported: `TestParityMidnight/midnight.test.ts:110` (4) |
| `midnight.test.ts:134` | rejects a full direct repay with asset cap %s | Ported: `TestParityMidnight/midnight.test.ts:134` (3) |
| `midnight.test.ts:163` | rejects a Midnight fee above the requested rate but within max_fee_bps | Ported: `TestParityMidnight/midnight.test.ts:163` (2) |
| `midnight.test.ts:171` | accepts no guard on $intent.action | Ported: `TestParityMidnight/midnight.test.ts:171` (3) |
| `midnight.test.ts:180` | checks approval tokens and authorization spender, owner, uniqueness and route | Ported: `TestParityMidnight/midnight.test.ts:180` (6) |
| `midnight.test.ts:221` | rejects a registered spender that is not the Midnight call target | Ported: `TestParityMidnight/midnight.test.ts:221` (2) |
| `midnight.test.ts:240` | requires an approval to cover the encoded pull on $intent.action | Ported: `TestParityMidnight/midnight.test.ts:240` (4) |
| `midnight.test.ts:262` | requires a zero approval to be immediately followed by a positive approval | Ported: `TestParityMidnight/midnight.test.ts:262` (4) |
| `midnight.test.ts:296` | rejects a Midnight prerequisite with %s authorization | Ported: `TestParityMidnight/midnight.test.ts:296` (2) |
| `midnight.test.ts:329` | checks the side, units, maker, and receiver of a borrow | Ported: `TestParityMidnight/midnight.test.ts:329` (4) |
| `midnight.test.ts:367` | rejects a Midnight borrow with $change | Ported: `TestParityMidnight/midnight.test.ts:367` (4) |
| `midnight.test.ts:412` | rejects a Midnight borrow with $change | Ported: `TestParityMidnight/midnight.test.ts:412` (2) |
| `midnight.test.ts:451` | rejects a Midnight lend with $change | Ported: `TestParityMidnight/midnight.test.ts:451` (2) |
| `midnight.test.ts:485` | rejects a direct repay with tampered flags, fills or collateral receiver | Ported: `TestParityMidnight/midnight.test.ts:485` (7) |
| `midnight.test.ts:542` | rejects a zero collateral receiver on a %s repay with a withdrawal | Ported: `TestParityMidnight/midnight.test.ts:542` (4) |
| `midnight.test.ts:592` | rejects loan-token approval when direct repay only withdraws collateral | Ported: `TestParityMidnight/midnight.test.ts:592` (3) |
| `midnight.test.ts:638` | checks zero and whole-balance collateral withdrawals on $intent.action ($intent.amount.unit) | Ported: `TestParityMidnight/midnight.test.ts:638` (20) |
| `midnight.test.ts:718` | accepts a zero collateral receiver on repay-only $intent.action | Ported: `TestParityMidnight/midnight.test.ts:718` (2) |
| `midnight.test.ts:753` | rejects a zero exact buy target | Ported: `TestParityMidnight/midnight.test.ts:753` (1) |
| `midnight.test.ts:775` | rejects a finite units target for a full direct repay | Ported: `TestParityMidnight/midnight.test.ts:775` (2) |
| `midnight.test.ts:799` | rejects an assets selector for a full direct repay even with a maximum target | Ported: `TestParityMidnight/midnight.test.ts:799` (1) |
| `midnight.test.ts:820` | rejects a market repay with a maximum target in $unit mode | Ported: `TestParityMidnight/midnight.test.ts:820` (2) |
| `midnight.test.ts:852` | rejects an all-mode Midnight withdrawal via a units-target sell bundle | Ported: `TestParityMidnight/midnight.test.ts:852` (1) |
| `midnight.test.ts:875` | rejects a decoded Midnight offer-publication selector as a market action | Ported: `TestParityMidnight/midnight.test.ts:875` (1) |
| `midnight.test.ts:921` | rejects a selector for $wrong.intent.action when verifying $requested.intent.action | Ported: `TestParityMidnight/midnight.test.ts:921` (3) |
| `midnight.test.ts:951` | rejects zero exact core withdrawal and collateral amounts | Ported: `TestParityMidnight/midnight.test.ts:951` (2) |
| `midnight.test.ts:993` | checks native value against the pull and verifies wrapped native token | Ported: `TestParityMidnight/midnight.test.ts:993` (5) |
| `midnight.test.ts:1090` | rejects rate guards that cannot be verified from calldata | Ported: `TestParityMidnight/midnight.test.ts:1090` (2) |
| `midnight.test.ts:1101` | rejects wrong-side and unknown guards on %o | Ported: `TestParityMidnight/midnight.test.ts:1101` (8) |
| `midnight.test.ts:1118` | rejects a missing amount on $intent.action | Ported: `TestParityMidnight/midnight.test.ts:1118` (3) |
| `midnight.test.ts:1132` | rejects malformed collateral withdrawal requests with typed errors | Ported: `TestParityMidnight/midnight.test.ts:1132` (3) |
| `midnight.test.ts:1156` | rejects collateral withdrawals on a lend that carries a leftover list | Ported: `TestParityMidnight/midnight.test.ts:1156` (1) |
| `midnight.test.ts:1199` | rejects a fee on $intent.action that carries a leftover referral fee | Ported: `TestParityMidnight/midnight.test.ts:1199` (2) |
| `midnight.test.ts:1241` | rejects null collateral lists instead of treating them as omitted | Ported: `TestParityMidnight/midnight.test.ts:1241` (2) |
| `midnight.test.ts:1260` | rejects non-asset and non-unit amounts on direct withdraw | Ported: `TestParityMidnight/midnight.test.ts:1260` (1) |
| `midnight.test.ts:1269` | checks explicit guards against the primary target for $intent.action | Ported: `TestParityMidnight/midnight.test.ts:1269` (6) |
| `midnight.test.ts:1295` | rejects a lend whose pull exceeds the request's maximum assets | Ported: `TestParityMidnight/midnight.test.ts:1295` (1) |
| `midnight.test.ts:1315` | rejects a units-target borrow that weakens a caller-specified minimum receipt | Ported: `TestParityMidnight/midnight.test.ts:1315` (2) |
| `midnight.test.ts:1347` | requires the owner and receiver even for all withdrawals | Ported: `TestParityMidnight/midnight.test.ts:1347` (3) |
| `midnight.test.ts:1373` | rejects zero encoded units for all-mode $intent.action | Ported: `TestParityMidnight/midnight.test.ts:1373` (4) |
| `midnight.test.ts:1398` | rejects a zero all-mode leg in a core collateral withdrawal | Ported: `TestParityMidnight/midnight.test.ts:1398` (2) |
| `midnight.test.ts:1439` | rejects a reordered collateral list when checking the market hash | Ported: `TestParityMidnight/midnight.test.ts:1439` (1) |
| `midnight.test.ts:1462` | decodes all multicall legs and rejects a malformed leg | Ported: `TestParityMidnight/midnight.test.ts:1462` (2) |
| `midnight.test.ts:1476` | rejects a core collateral withdrawal with invalid $change | Ported: `TestParityMidnight/midnight.test.ts:1476` (4) |
| `midnight.test.ts:1646` | verifies native and auto-funded bundle supply with optional prerequisites | Ported: `TestParityMidnight/midnight.test.ts:1646` (2) |
| `midnight.test.ts:1695` | still accepts direct core supplyCollateral when funding and expires_at are set | Ported: `TestParityMidnight/midnight.test.ts:1695` (4) |
| `midnight.test.ts:1711` | rejects non-empty $label in midnightBundlesV2CancelAndMake | Ported: `TestParityMidnight/midnight.test.ts:1711` (17) |
| `midnight.test.ts:1762` | rejects zero deadline, zero value, budget overrun, non-wNative collateral, and unauthorized funding | Ported: `TestParityMidnight/midnight.test.ts:1762` (11) |
| `midnight.test.ts:1838` | rejects tampered prerequisites on native supply_collateral | Ported: `TestParityMidnight/midnight.test.ts:1838` (4) |
| `midnight.test.ts:1899` | rejects native value when the intent has no funding | Ported: `TestParityMidnight/midnight.test.ts:1899` (1) |
| `midnight.test.ts:1907` | rejects a MidnightBundlesV2 function outside the take rules | Ported: `TestParityMidnight/midnight.test.ts:1907` (1) |
| `midnightAdapter.test.ts:111` | accepts the requested sell %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:111` (7) |
| `midnightAdapter.test.ts:124` | rejects a bound the builder never encodes under a slippage guard %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:124` (5) |
| `midnightAdapter.test.ts:138` | accepts any floor up to uint128 on an all-credit sale under a slippage guard | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:138` (1) |
| `midnightAdapter.test.ts:151` | rejects an unexpected call sequence %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:151` (4) |
| `midnightAdapter.test.ts:159` | rejects the wrong bundle | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:159` (1) |
| `midnightAdapter.test.ts:164` | requires the intended vault even if the bundle withdraws only repaid credit | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:164` (1) |
| `midnightAdapter.test.ts:171` | fails closed without a registered bundle on chain %i | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:171` (2) |
| `midnightAdapter.test.ts:176` | rejects native value | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:176` (1) |
| `midnightAdapter.test.ts:181` | rejects malformed or noncanonical data %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:181` (4) |
| `midnightAdapter.test.ts:189` | rejects an unexpected selector %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:189` (2) |
| `midnightAdapter.test.ts:200` | rejects an unexpected or invalid adapter %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:200` (3) |
| `midnightAdapter.test.ts:209` | rejects an altered market %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:209` (5) |
| `midnightAdapter.test.ts:225` | rejects a loan token that differs from the trusted asset | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:225` (1) |
| `midnightAdapter.test.ts:230` | rejects the wrong target amount or unit %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:230` (7) |
| `midnightAdapter.test.ts:250` | rejects a weaker bound %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:250` (2) |
| `midnightAdapter.test.ts:258` | rejects an unsupported or missing guard %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:258` (7) |
| `midnightAdapter.test.ts:278` | rejects disallowed offer fills %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:278` (5) |
| `midnightAdapter.test.ts:290` | accepts a lend-side offer with no seller receiver, which it never pays | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:290` (1) |
| `midnightAdapter.test.ts:295` | rejects a fill on another market | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:295` (1) |
| `midnightAdapter.test.ts:301` | rejects an incorrect or malformed group %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:301` (3) |
| `midnightAdapter.test.ts:306` | rejects a maker different from the requested maker | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:306` (1) |
| `midnightAdapter.test.ts:311` | requires all fills to use one maker when the request omits it | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:311` (1) |
| `midnightAdapter.test.ts:317` | rejects a reduce-only offer | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:317` (1) |
| `midnightAdapter.test.ts:323` | rejects the deadline %s | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:323` (2) |
| `midnightAdapter.test.ts:433` | accepts a maxContinuousFee within max_continuous_fee %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:433` (3) |
| `midnightAdapter.test.ts:443` | rejects a maxContinuousFee above max_continuous_fee or a malformed ceiling %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:443` (5) |
| `midnightAdapter.test.ts:459` | rejects a buy bound the builder never encodes under a slippage guard %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:459` (4) |
| `midnightAdapter.test.ts:472` | accepts the requested funding %o | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:472` (5) |
| `midnightAdapter.test.ts:479` | accepts the requested buy %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:479` (4) |
| `midnightAdapter.test.ts:490` | rejects a sell entrypoint for a buy and a buy entrypoint for a sell | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:490` (2) |
| `midnightAdapter.test.ts:495` | rejects native value and the wrong bundle | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:495` (2) |
| `midnightAdapter.test.ts:504` | rejects the wrong target amount or unit %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:504` (3) |
| `midnightAdapter.test.ts:515` | rejects a weaker bound %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:515` (2) |
| `midnightAdapter.test.ts:524` | rejects an unsupported guard %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:524` (4) |
| `midnightAdapter.test.ts:537` | rejects disallowed offer fills %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:537` (5) |
| `midnightAdapter.test.ts:553` | rejects the deadline %s | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:553` (2) |
| `midnightAdapter.test.ts:559` | rejects another funding adapter %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:559` (11) |
| `midnightAdapter.test.ts:597` | rejects malformed funding data %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:597` (4) |
| `midnightAdapter.test.ts:618` | rejects a malformed taker callback %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:618` (4) |
| `midnightAdapter.test.ts:630` | error: CalldataUnsupportedError for a nonzero boundContract | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:630` (1) |
| `midnightAdapter.test.ts:638` | rejects another funding market %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:638` (3) |
| `midnightAdapter.test.ts:668` | rejects midnight_market funding from the order's own market | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:668` (1) |
| `midnightAdapter.test.ts:690` | rejects a funding market of another loan token %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:690` (2) |
| `midnightAdapter.test.ts:721` | rejects a missing or unknown funding type %# | Ported: `TestParityMidnightAdapter/midnightAdapter.test.ts:721` (2) |
| `midnightAdapterSdk.test.ts:66` | verifies a $order.amount.unit sell and rejects a substituted adapter | Ported: `TestParityMidnightAdapter/midnightAdapterSdk.test.ts:66` (6) |
| `midnightAdapterSdk.test.ts:112` | accepts the SDK's analytics metadata after the call | Ported: `TestParityMidnightAdapter/midnightAdapterSdk.test.ts:112` (1) |
| `midnightAdapterSdk.test.ts:129` | verifies the SDK call and rejects an altered target or a weaker bound | Ported: `TestParityMidnightAdapter/midnightAdapterSdk.test.ts:129` (600) |
| `midnightAdapterSdk.test.ts:254` | verifies the SDK call and rejects a weaker bound or another funding source | Ported: `TestParityMidnightAdapter/midnightAdapterSdk.test.ts:254` (600) |
| `midnightAdapterSdk.test.ts:331` | verifies a buy funded by %o and rejects another funding source | Ported: `TestParityMidnightAdapter/midnightAdapterSdk.test.ts:331` (10) |
| `midnightMakers.test.ts:337` | default: accepts the Actions API %s fixture | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:337` (6) |
| `midnightMakers.test.ts:347` | behavior: accepts an SDK-built $action $type publication | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:347` (8) |
| `midnightMakers.test.ts:356` | behavior: accepts collateral supplied with native funding on make_borrow | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:356` (1) |
| `midnightMakers.test.ts:365` | behavior: verifies a variable-rate funded make_lend | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:365` (2) |
| `midnightMakers.test.ts:372` | error: variable-rate make_lend with $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:372` (3) |
| `midnightMakers.test.ts:401` | behavior: variable-rate make_lend offers carry an unbounded asset cap | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:401` (1) |
| `midnightMakers.test.ts:412` | behavior: verifies %s offers with an arbitrary salt and matching callback | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:412` (2) |
| `midnightMakers.test.ts:424` | error: rejects a variable-rate make_lend with $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:424` (2) |
| `midnightMakers.test.ts:434` | error: rejects variable-rate offers capped at the funded amount | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:434` (1) |
| `midnightMakers.test.ts:442` | error: rejects variable-rate offers without the derived callback | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:442` (1) |
| `midnightMakers.test.ts:450` | error: rejects Blue parking without a variable-rate funding source | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:450` (1) |
| `midnightMakers.test.ts:458` | error: rejects a wallet approval to Midnight on a variable-rate make_lend | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:458` (1) |
| `midnightMakers.test.ts:473` | error: rejects an offer with $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:473` (10) |
| `midnightMakers.test.ts:536` | error: rejects a sell offer paying another receiver | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:536` (1) |
| `midnightMakers.test.ts:544` | error: rejects a rate leaf committing another rate | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:544` (1) |
| `midnightMakers.test.ts:559` | error: rejects a restricted taker | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:559` (1) |
| `midnightMakers.test.ts:567` | error: rejects a hidden extra offer before decoding it | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:567` (1) |
| `midnightMakers.test.ts:578` | error: rejects a payload with fewer offers than entries | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:578` (1) |
| `midnightMakers.test.ts:594` | error: CalldataUnsupportedError for an unknown funding source | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:594` (1) |
| `midnightMakers.test.ts:612` | error: rejects a root that does not commit to the payload | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:612` (1) |
| `midnightMakers.test.ts:622` | error: CalldataDecodeError on $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:622` (3) |
| `midnightMakers.test.ts:640` | error: rejects a publication with $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:640` (6) |
| `midnightMakers.test.ts:682` | error: rejects a publication sent to Midnight directly | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:682` (1) |
| `midnightMakers.test.ts:690` | error: rejects a mismatched amount unit | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:690` (1) |
| `midnightMakers.test.ts:703` | error: rejects a loan-token approval $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:703` (3) |
| `midnightMakers.test.ts:738` | error: rejects a loan-token approval on make_borrow | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:738` (1) |
| `midnightMakers.test.ts:754` | error: rejects collateral on a request without collateral_supplies | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:754` (1) |
| `midnightMakers.test.ts:765` | error: rejects native value above the collateral amount | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:765` (1) |
| `midnightMakers.test.ts:780` | error: rejects a rate request entry without rate_wad | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:780` (1) |
| `midnightMakers.test.ts:801` | error: CalldataDecodeError on a payload that inflates past the size cap | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:801` (1) |
| `midnightMakers.test.ts:823` | error: rejects a non-object offer entry | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:823` (1) |
| `midnightMakers.test.ts:843` | error: rejects an unsorted collateral tuple on make_borrow | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:843` (2) |
| `midnightMakers.test.ts:869` | behavior: every MidnightBundlesV2 chain can derive the BlueBuyCallback | Mapped: `TestMidnightBundleCallbackDeployments` |
| `midnightMakers.test.ts:881` | behavior: accepts a rate entry without a tick | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:881` (1) |
| `midnightMakers.test.ts:897` | error: rejects an unknown offers type | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:897` (1) |
| `midnightMakers.test.ts:912` | error: rejects a proof sibling that does not match the activated root | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:912` (1) |
| `midnightMakers.test.ts:939` | error: rejects a variable-rate make_lend that parks $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:939` (2) |
| `midnightMakers.test.ts:958` | error: rejects payload items whose ratifier data cannot rebuild the tree | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:958` (1) |
| `midnightMakers.test.ts:977` | error: rejects a collateral market whose id cannot be computed | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:977` (1) |
| `midnightMakers.test.ts:999` | error: rejects a collateral market on $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:999` (3) |
| `midnightMakers.test.ts:1019` | error: rejects native value without wrapped-native collateral | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1019` (2) |
| `midnightMakers.test.ts:1041` | error: rejects a Blue market whose loan token differs from the offers' | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1041` (1) |
| `midnightMakers.test.ts:1075` | default | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1075` (1) |
| `midnightMakers.test.ts:1080` | error: rejects $mutation | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1080` (3) |
| `midnightMakers.test.ts:1104` | error: rejects native value on a non-wrapped-native loan token | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1104` (1) |
| `midnightMakers.test.ts:1116` | error: rejects native value above the funding budget | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1116` (1) |
| `midnightMakers.test.ts:1130` | error: rejects another MidnightBundlesV2 function | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1130` (1) |
| `midnightMakers.test.ts:1150` | error: rejects a price entry without a tick | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1150` (1) |
| `midnightMakers.test.ts:1171` | error: rejects grouped offers that mix loan tokens | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1171` (1) |
| `midnightMakers.test.ts:1204` | error: rejects a sparse offer entry list | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1204` (1) |
| `midnightMakers.test.ts:1221` | error: rejects a native-funded variable-rate approval that covers only the ERC-20 part | Ported: `TestParityMidnightMakers/midnightMakers.test.ts:1221` (1) |
| `midnightOffers.test.ts:71` | verifies %s | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:71` (6) |
| `midnightOffers.test.ts:75` | checks the group, market, amount and optional maker against the request | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:75` (6) |
| `midnightOffers.test.ts:95` | rejects lowering the encoded min_assets floor on a borrow take | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:95` (2) |
| `midnightOffers.test.ts:120` | rejects raising the encoded max_assets cap on a lend take | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:120` (2) |
| `midnightOffers.test.ts:151` | checks the group inside every fill | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:151` (1) |
| `midnightOffers.test.ts:175` | rejects $mutation in the same group with maker omitted | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:175` (2) |
| `midnightOffers.test.ts:218` | rejects a take with a rate guard that cannot be verified locally | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:218` (1) |
| `midnightOffers.test.ts:225` | rejects wrong-side and unknown guards on $0.intent.action | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:225` (6) |
| `midnightOffers.test.ts:244` | checks the cancel group, owner, amount and nested calldata | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:244` (5) |
| `midnightOffers.test.ts:280` | rejects invalid cancellation groups ($group) | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:280` (6) |
| `midnightOffers.test.ts:317` | rejects an empty batch of cancellations | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:317` (1) |
| `midnightOffers.test.ts:336` | rejects a non-cancellation call on the Midnight contract | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:336` (1) |
| `midnightOffers.test.ts:356` | checks a funding withdrawal against the backend's direct Blue withdrawal shape | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:356` (8) |
| `midnightOffers.test.ts:380` | rejects a different Blue selector for withdrawing funding | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:380` (1) |
| `midnightOffers.test.ts:396` | rejects invalid funding address %s | Ported: `TestParityMidnightOffers/midnightOffers.test.ts:396` (2) |
| `midnightOffersSdk.test.ts:57` | rejects a group value that cannot be converted to a regex input | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:57` (1) |
| `midnightOffersSdk.test.ts:76` | rejects a single take fill with a different $field | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:76` (4) |
| `midnightOffersSdk.test.ts:120` | rejects the collateral take action without collateral supplies | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:120` (2) |
| `midnightOffersSdk.test.ts:142` | verifies a paid $intent.action and rejects a changed fee or recipient | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:142` (6) |
| `midnightOffersSdk.test.ts:282` | verifies SDK-built $intent.action and rejects modified parameters | Ported: `TestParityMidnightOffers/midnightOffersSdk.test.ts:282` (44) |
| `midnightSdk.test.ts:178` | rejects a fill from a different market in an SDK-built Midnight borrow | Ported: `TestParityMidnight/midnightSdk.test.ts:178` (1) |
| `midnightSdk.test.ts:222` | rejects reduceOnly=$reduceOnly for $action | Ported: `TestParityMidnight/midnightSdk.test.ts:222` (2) |
| `midnightSdk.test.ts:253` | verifies an SDK-built Midnight withdrawal with a deadline inside the borrow cutoff | Ported: `TestParityMidnight/midnightSdk.test.ts:253` (1) |
| `midnightSdk.test.ts:304` | verifies SDK-built $intent.action and rejects modified parameters | Ported: `TestParityMidnight/midnightSdk.test.ts:304` (69) |
| `midnightSdk.test.ts:350` | verifies SDK-built native midnight.supply_collateral and rejects modified parameters | Ported: `TestParityMidnight/midnightSdk.test.ts:350` (12) |
| `vaultSdk.test.ts:80` | binds %s approvals to the requested asset | Ported: `TestParityVault/vaultSdk.test.ts:80` (12) |
| `vaultSdk.test.ts:171` | verifies a vault deposit with an SDK-encoded ERC-2612 permit | Ported: `TestParityVault/vaultSdk.test.ts:171` (1) |
| `vaultSdk.test.ts:189` | checks that a %s vault redemption's permit or approval covers the encoded shares | Ported: `TestParityVault/vaultSdk.test.ts:189` (12) |
| `vaultSdk.test.ts:325` | rejects a nonzero share amount on an exact-asset Vault withdrawal | Ported: `TestParityVault/vaultSdk.test.ts:325` (1) |
| `vaultSdk.test.ts:347` | rejects a zero requested Vault withdrawal in %s using the opposite slot | Ported: `TestParityVault/vaultSdk.test.ts:347` (2) |
| `vaultSdk.test.ts:376` | rejects a zero requested Vault withdrawal in %s with both encoded amounts zero | Ported: `TestParityVault/vaultSdk.test.ts:376` (4) |
| `vaultSdk.test.ts:421` | rejects a deposit whose requested and encoded assets are both zero | Ported: `TestParityVault/vaultSdk.test.ts:421` (1) |
| `vaultSdk.test.ts:445` | rejects a signed zero share permit for $intent.action | Ported: `TestParityVault/vaultSdk.test.ts:445` (4) |
| `vaultSdk.test.ts:483` | rejects a second encoded market on an in-kind redemption | Ported: `TestParityVault/vaultSdk.test.ts:483` (2) |
| `vaultSdk.test.ts:506` | rejects an unsigned nonzero share permit alongside a Vault approval | Ported: `TestParityVault/vaultSdk.test.ts:506` (2) |
| `vaultSdk.test.ts:540` | rejects the wrong Vault bundle selector for $current.intent.action | Ported: `TestParityVault/vaultSdk.test.ts:540` (4) |
| `vaultSdk.test.ts:560` | rejects disabled share-price ceilings for $intent.action | Ported: `TestParityVault/vaultSdk.test.ts:560` (12) |
| `vaultSdk.test.ts:593` | rejects a zero share-price floor for exact-asset force-withdraw | Ported: `TestParityVault/vaultSdk.test.ts:593` (4) |
| `vaultSdk.test.ts:622` | rejects a signed zero share permit $mode | Ported: `TestParityVault/vaultSdk.test.ts:622` (3) |
| `vaultSdk.test.ts:676` | rejects a deposit fee above the requested rate but within max_fee_bps | Ported: `TestParityVault/vaultSdk.test.ts:676` (2) |
| `vaultSdk.test.ts:685` | verifies SDK-built $intent.action and rejects modified parameters | Ported: `TestParityVault/vaultSdk.test.ts:685` (72) |
| `verifyCalldata.test.ts:38` | verifies %s and rejects another vault | Mapped: `TestVaultVectors` |
| `verifyCalldata.test.ts:48` | rejects non-string action $action without coercing it | JS-only: Go requires a string action in a typed intent; JavaScript coercion does not apply. |
| `verifyCalldata.test.ts:63` | rejects a non-asset unit on $intent.action even when the value matches | Ported: `TestParityVault/verifyCalldata.test.ts:63` (4) |
| `verifyCalldata.test.ts:76` | rejects invalid call metadata %o | Mapped: `TestCalldataCallJSON` |
| `verifyCalldata.test.ts:86` | rejects a non-array call list %s | Ported: `TestParityVault/verifyCalldata.test.ts:86` (3) |
| `verifyCalldata.test.ts:93` | rejects invalid withdrawal amount %o | Ported: `TestParityVault/verifyCalldata.test.ts:93` (2) |
| `verifyCalldata.test.ts:101` | rejects malformed call entry %s with a typed error | Ported: `TestParityVault/verifyCalldata.test.ts:101` (3) |
| `verifyCalldata.test.ts:114` | resolves the contract on the intended chain | Ported: `TestParityVault/verifyCalldata.test.ts:114` (3) |
| `verifyCalldata.test.ts:126` | rejects invalid or unsupported chain ID $chain_id | Ported: `TestParityVault/verifyCalldata.test.ts:126` (2) |
| `verifyCalldata.test.ts:142` | rejects a malformed or zero account: %s | Ported: `TestParityVault/verifyCalldata.test.ts:142` (2) |
| `verifyCalldata.test.ts:151` | rejects a malformed or zero approval address: %s | Ported: `TestParityVault/verifyCalldata.test.ts:151` (2) |
| `verifyCalldata.test.ts:165` | rejects a malformed vault before checking the call list | Ported: `TestParityVault/verifyCalldata.test.ts:165` (1) |
| `verifyCalldata.test.ts:174` | rejects zero vault even when the intent and calldata agree | Ported: `TestParityVault/verifyCalldata.test.ts:174` (1) |
| `verifyCalldata.test.ts:198` | rejects an invalid fee cap before checking the call list: %s | Ported: `TestParityVault/verifyCalldata.test.ts:198` (3) |
| `verifyCalldata.test.ts:210` | checks the calldata rather than kind | Ported: `TestParityVault/verifyCalldata.test.ts:210` (5) |
| `verifyCalldata.test.ts:231` | checks the assets and native value | Ported: `TestParityVault/verifyCalldata.test.ts:231` (2) |
| `verifyCalldata.test.ts:240` | requires the original request to authorize the full native deposit value | Ported: `TestParityVault/verifyCalldata.test.ts:240` (6) |
| `verifyCalldata.test.ts:282` | rejects a partial native value below the authorized full amount | Ported: `TestParityVault/verifyCalldata.test.ts:282` (2) |
| `verifyCalldata.test.ts:303` | checks the embedded deposit permit encoding without verifying the signature | Ported: `TestParityVault/verifyCalldata.test.ts:303` (11) |
| `verifyCalldata.test.ts:390` | rejects the contract's invalid 100% referral fee even at the maximum caller cap | Ported: `TestParityVault/verifyCalldata.test.ts:390` (1) |
| `verifyCalldata.test.ts:413` | caps the referral fee and checks its destination | Ported: `TestParityVault/verifyCalldata.test.ts:413` (2) |
| `verifyCalldata.test.ts:429` | requires an approval to the deposit bundle that covers the deposit | Ported: `TestParityVault/verifyCalldata.test.ts:429` (6) |
| `verifyCalldata.test.ts:456` | checks both legs of a deposit approval reset | Ported: `TestParityVault/verifyCalldata.test.ts:456` (5) |
| `verifyCalldata.test.ts:496` | binds the approval to the vault share token and the exit target for $intent.action | Ported: `TestParityVault/verifyCalldata.test.ts:496` (9) |
| `verifyCalldata.test.ts:525` | requires the account to receive any referral fee on an all withdrawal | Ported: `TestParityVault/verifyCalldata.test.ts:525` (2) |
| `verifyCalldata.test.ts:555` | checks recipients for nested calls without comparing an all-mode share count | Ported: `TestParityVault/verifyCalldata.test.ts:555` (4) |
| `verifyCalldata.test.ts:594` | verifies SDK-built mixed adapter data and rejects a repeated empty route | Ported: `TestParityVault/verifyCalldata.test.ts:594` (4) |
| `verifyCalldata.test.ts:637` | rejects a force-redeem leg on behalf of a different account | Ported: `TestParityVault/verifyCalldata.test.ts:637` (2) |
| `verifyCalldata.test.ts:688` | rejects a native value on a force redemption | Ported: `TestParityVault/verifyCalldata.test.ts:688` (1) |
| `verifyCalldata.test.ts:701` | rejects a force-redemption multicall without a deallocation | Ported: `TestParityVault/verifyCalldata.test.ts:701` (1) |
| `verifyCalldata.test.ts:723` | rejects a force redemption with the wrong %s selector | Ported: `TestParityVault/verifyCalldata.test.ts:723` (3) |
| `verifyCalldata.test.ts:758` | rejects invalid force-deallocation %s | Ported: `TestParityVault/verifyCalldata.test.ts:758` (3) |
| `verifyCalldata.test.ts:806` | checks the market in an in-kind redemption | Ported: `TestParityVault/verifyCalldata.test.ts:806` (2) |
| `verifyCalldata.test.ts:823` | reports a missing withdrawal amount as an amount.unit error | Ported: `TestParityVault/verifyCalldata.test.ts:823` (1) |
| `verifyCalldata.test.ts:840` | requires the action-specific intent fields | JS-only: TypeScript compile-time union and required-property assertions do not apply to Go's struct API. |
| `verifyCalldata.test.ts:923` | default: production source imports morpho-sdk ABIs and only the 0x swap check from the root | JS-only: The JavaScript SDK import-boundary assertions do not apply to the Go module. |
| `verifyCalldata.test.ts:934` | error: flags %s | JS-only: The JavaScript SDK import-boundary assertions do not apply to the Go module. |
| `verifyCalldata.test.ts:954` | behavior: allows %s | JS-only: The JavaScript SDK import-boundary assertions do not apply to the Go module. |

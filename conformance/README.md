# Conformance corpus

This directory contains 369 focused conformance cases for testing the carrier, structural, and
semantic requirements of Judgment Pack Core `0.6.0`, plus five advisory vectors. It is
versioned with the draft but is not yet a complete or normative conformance suite. Evaluator
behavior is out of scope *here*: it has its
own corpus, in [`evaluation/`](evaluation/README.md), which is normative for the evaluator conformance
class of §3.4. A document-conformance result never depends on it. Nor is the checkpoint witness
statement in scope here: [`witness/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/witness)
holds the 54 vectors of its companion document,
[`spec/checkpoint-witness.md`](../spec/checkpoint-witness.md), which are staged until the next
`specVersion` opens: in no corpus, and not served by the site. Nor are the delegation statement
cases of RFC 0030's amendment, in [`delegation/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/delegation), staged in no corpus and not served by the site. Nor are the action receipt
vectors of the dialect companion's §10, in
[`action-receipt/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/action-receipt),
staged in no corpus and not served by the site. Nor are the receipt-member vectors, in
[`receipt-members/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/receipt-members):
a version 3 receipt with an optional, signed member and without it, as
[`spec/dialect.md`](../spec/dialect.md) §5.2 reads it, `callRef` first, staged in no corpus and not
served by the site. `action-receipt/` holds the action-receipt members of dialect §10 and the
dry-run receipt, in the forms of the gateway's corpus; `receipt-members/` holds optional members of
the dialect receipt (`callRef`); neither holds the other's. Nor is the dialect:
[`dialect/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/dialect)
holds the reference Runner's 47 preparation vectors for its companion document,
[`spec/dialect.md`](../spec/dialect.md), recorded under Core `0.2.0-draft`, and 46 recorded again
under Core `0.3.0` beside them, staged until the next `specVersion` opens: in no corpus, and not
served by the site. The [Policy offline-reader promotion](policy/1.0.0/README.md)
holds 124 agreement vectors for [its draft companion class](../spec/policy.md).
RFC 0023 has conditional draft approval upon required green CI and PR 218 merge;
the default branch remains Review until then. These vectors become a released
corpus only under their exact Policy tag and a maintainer-published GitHub
release. Passing fixtures alone establishes no Core or Policy conformance claim.

The hand-written
[`conformance/workflow`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/workflow)
contract fixture exercises RFC 0020's workflow document, output, summary, sample,
verifier-refusal and drift forms. It is schema and byte-rule test data, not a recorded executor
run or a workflow conformance corpus.

[`manifest.json`](manifest.json) is the machine-readable case index. Its shape is defined by
[`manifest.schema.json`](manifest.schema.json).

## Layers

- `carrier/` contains inputs held at the carrier layer, before schema validation: most must be
  rejected (malformed JSON, trailing data, truncated input; duplicate-member cases must be parsed
  with duplicate detection), and a few are valid and show what the carrier accepts (trailing
  whitespace, a valid surrogate pair).
- `structural/` contains well-formed JSON documents that fail the normative JSON Schema. JPS testing
  asserts the schema's `uri`, `date`, and `date-time` formats even though some general-purpose JSON
  Schema libraries treat `format` as annotation-only by default.
- `semantic/` contains documents that pass structural validation but fail a prose requirement, or
  cannot be fully interpreted with the case's declared consumer capabilities.
- `valid/` contains documents expected to pass carrier, structural, and semantic checks. A valid
  result does not claim factual truth, authority, operational fitness, or anything about an
  evaluator: evaluator conformance is claimed against `evaluation/`, never against this layer.
- `advisory/` contains semantically conforming documents for recommended checks that do not affect
  conformance. Their `expectedAdvisories` entries use the manifest's closed advisory diagnostic
  vocabulary and record mode-specific severity; an empty array expects a clean advisory result.
  Its `diagnostic-negative/manifest.json` separately carries three malformed diagnostic rows and
  two positive controls; those contract checks are not pack vectors and are not part of either
  headline count.

Validation proceeds in layer order. A runner should stop a case at its target layer rather than
reporting downstream diagnostics for content that failed an earlier layer.

## Manifest expectations

Each case records:

- `layer` — the highest layer exercised by the case;
- `expectedResult` — `valid`, `invalid`, or `unsupported`;
- `expectedDiagnostic` — the primary provisional diagnostic code and JSON Pointer, or `null` for a
  valid case;
- `specSection` — the draft section that motivates the expectation; and
- optional `supportedExtensions` — the required-extension capabilities available to the consumer
  for that case. When omitted, the capability set is empty. A specification-defined name such as
  `org.judgmentpack.annotations` may appear there; it is never requirable, so listing it changes
  nothing (Core §8.2); and
- optional `expectedDiagnostics` — every finding of a case that gives more than one, with
  `expectedDiagnostic` as its first item. One case uses it:
  `structural-value-set-reference-and-value-operator-equals`, which holds two §7.4 refusals of one
  condition: the condition carries both `value` and `valueSet`, and it carries `valueSet` under the
  operator `equals` rather than `in`. It gives `JPS-STRUCTURE-VALUE-SET-REFERENCE` for each, at
  `/rules/0/when` and at `/rules/0/when/operator`.

The manifest's `readerProfiles` names the ceiling profiles a reader runs the cases under (Core §4.1).
A case whose fixture declares the `extended` profile is run by a reader that supports it, under the
extended value of every row; a reader that supports only `base` refuses that fixture with the one
diagnostic of §4.1, `profile-unsupported`, and reports the case as not run under an unsupported
profile, not failed. That is not the `expectedResult` `unsupported` below, which names a missing
required extension.

Advisory cases additionally record `expectedAdvisories`. `diagnosticVocabulary.advisory` closes the
names those entries may use; advisory findings do not change `expectedResult` or
`expectedDiagnostic`.

`unsupported` is distinct from `invalid`: the document is structurally readable and semantically
well-formed, but the consumer lacks a capability named by `metadata.requiredExtensions`.

Diagnostic codes in this corpus are test metadata, not yet a normative cross-implementation
diagnostic contract. The recorded diagnostic is the primary expected result; implementations may
also report additional detail. A pointer to a missing member identifies the location the member
would have occupied.

A structural code follows one rule: Core's code for the definition, where Core has one
(`JPS-STRUCTURE-LOCAL-ID`, `JPS-STRUCTURE-EXTENSION-NAME`, `JPS-STRUCTURE-IN-OPERAND`); otherwise the
corpus's code for the keyword that fails, where it uses one; otherwise one new code per keyword. Two
refusals take a code mapped from another keyword: `JPS-STRUCTURE-VALUE-SET-REFERENCE`, from `not` at
the condition and from `const` at `…/operator`; and `JPS-STRUCTURE-LOCAL-ID`, from the `not` under an
annotations object's `propertyNames`.

A case's findings compare as a set of (code, pointer) pairs. A keyword reported twice at one pointer,
as some validators or regular-expression engines report it, is one finding, and the order of
findings carries no meaning. A key that the annotated `extensions` object's `propertyNames` refuses
is one refusal, `JPS-STRUCTURE-EXTENSION-NAME` at the key, not one per branch of its `anyOf`.

A pointer to a refused key names the key's member, as the pointer for an extension-name refusal
does. A refused key and a refused value at that key therefore share one pointer, so the pair yields
one finding per code: a 65-character key whose value has 257 characters gives one
`JPS-STRUCTURE-MAX-LENGTH`, not two.

Core `0.5.0` added five codes (RFC 0031):

| Code | Layer | Where |
| --- | --- | --- |
| `JPS-STRUCTURE-MAX-LENGTH` | structural | an annotation key or string over its ceiling (§§4.1, 9.2) |
| `JPS-STRUCTURE-MIN-PROPERTIES` | structural | an empty annotations object (§9.2) |
| `JPS-STRUCTURE-MAX-PROPERTIES` | structural | an annotations object over its key ceiling (§§4.1, 9.2) |
| `JPS-STRUCTURE-VALUE-SET-REFERENCE` | structural | `value` beside `valueSet`, or `valueSet` with an operator other than `in` (§7.4) |
| `JPS-SEMANTIC-UNRESOLVED-VALUE-SET` | semantic | a `valueSet` naming no declared set (§3.3) |

RFC 0031's two advisory codes, `JPS-VALUE-SET-DUPLICATE-VALUE` and `JPS-VALUE-SET-UNREFERENCED`, are
outside conformance (#307) and no case states them.

Every fixture and evaluation pack RFC 0031 added is ASCII bytes: a character outside ASCII is a JSON
escape, one outside the Basic Multilingual Plane a surrogate pair, so no invisible character sits raw
in one (tests/test_core_050.py).

## Semantic checks represented here

The semantic cases exercise collection-local identifier uniqueness; declared outcome, evidence,
source, and exception-target references; reference-kind checking; recursive traversal of every
condition position for `evidence-present`; required-extension declaration consistency; and
required-extension capability negotiation.

Reference traversal must inspect every condition position, including root applicability, rule
conditions, exception conditions, and arbitrarily nested `all`, `any`, and `not` nodes. The focused
recursive fixture demonstrates the traversal requirement without defining an implementation
algorithm.

## Current boundary

This corpus does not test condition evaluation, resolution results, resource limits,
canonicalization, signatures, imports, or migration behavior. Condition and resolution results are
covered — as a seed corpus with stated gaps — by [`evaluation/`](evaluation/README.md). Future
expansion here should remain focused: one primary expectation per negative fixture, with positive,
boundary, and adversarial counterparts added when the corresponding semantics become normative.

Every fixture declares `specVersion` `0.6.0`, which is exact. `structural/invalid-spec-version.json`
instead declares `0.2.0-draft`, which is the negative case: an unedited pack of an earlier version must be
re-declared to be structurally conforming to this release, and re-declaring it also opts it into this
release's evaluator semantics without conferring conformance on any implementation (§11).

## Document ceiling profiles

`conformance/evaluation/staged/profiles.json` is a hand-written structural admission suite for Core §4.1.
Its shared pack has eight routes; each case explicitly supplies the declaration (or omits it),
reader `profiles`, routes to append, and expected result. The same nine-route pack is refused
under base and admitted under extended. These are admission vectors, not an evaluation claim.
`tests/test_profiles.py` runs them and the shared Dialect declaration cases in both languages.

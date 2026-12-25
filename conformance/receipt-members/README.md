# Receipt member vectors

Hand-written vectors for the optional, signed members of a version 3 receipt (gateway §1.2a), as
[`spec/dialect.md`](../../spec/dialect.md) reads them. The first member is `callRef` (§5.2, check 1).
They are staged: in no corpus, in no release bundle, not served by the site, and normative for
nothing, and no claim may cite them. They change no answer: each states what the text already says.
Every value is synthetic.

This directory holds optional members of the dialect receipt (`callRef`).
[`../action-receipt/`](../action-receipt/) holds the action-receipt members of dialect §10 and the
dry-run receipt, in the forms of the gateway's corpus. Neither holds the other's.

## The key

Every receipt is signed under RFC 8032 section 7.1 TEST 1's published seed,
`9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60`. Its public key is
`d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a` and its key identifier
`21fe31dfa154a261626bf854046fd227`. It signs nothing real. The signature is check 2's (§5.2): Ed25519
over the ASCII bytes `judgment-pack-gateway/receipt/3:` followed by the `canon` bytes of the receipt
with its `signature` member removed. [`manifest.json`](manifest.json) names the same key under
`signing`.

The reference gateway's corpus holds two vectors of `callRef`, `corpus/v3/stores/v3-call-ref-valid.json`
and `corpus/v3/stores/v3-call-ref-absent.json`: sealed sessions, signed under that corpus's own test
seed. The vectors here are not copies of them. Each is one receipt of its own, under the key above,
with no seal and no registry.

## The layout

```text
receipt-members/
  manifest.json          one row for each vector
  <member>/              one directory for each member, its name in kebab case (call-ref)
    <vector>/            one directory for each vector
      receipt.json       the signed receipt alone; every vector has it
      dialect.json       for a receipt a preparation reads, of kind "acquisition": the files
      case.json          a preparation verifier is given (§11); sources.json holds the receipt
      sources.json       of receipt.json as its one acquisition
      profiles.json
      preparation.json
```

The preparation files are named as the end-to-end vectors of format `4.0.0` name theirs. The dialect
here is of format `3.0.0`, which both of the repository's readers read: one `operation` source,
`ticket`, whose read copies one fact.

A later optional member of the dialect receipt takes a directory of its own beside `call-ref/`, and
a row in the manifest for each of its vectors. The action-receipt members of dialect §10 do not:
their vectors are in [`../action-receipt/`](../action-receipt/). Where a member of this directory
is shown on a receipt of kind `action`, no preparation reads that receipt, so such a vector holds
`receipt.json`, and its row gives no `preparationVerifier` answer; the table of such a vector gives
`none` for its preparation. A row holds the preparation files exactly when it gives that answer. Any other file a member's answers need sits beside
`receipt.json` and is named in the row's `files`.

Each row of the manifest gives the vector's `id`, its `member`, its `path`, its `receiptKind`, the
SHA-256 of each of its `files`, its `expected` answers and, for a receipt a preparation reads, its
`preparationDigest`.

## The answers

Each vector names four answers:

- `signature`: `verifies` when check 2's equation holds under the key. It is the same for every
  verifier, whatever members it knows.
- `verifierThatKnowsTheMember`: the answer of a verifier that holds the member to its form, as the
  reference gateway's verifier does from its release `v0.40.0`: `accepted`, or `malformed`. For
  `callRef`, §5.2, check 1, says that such a verifier holds the member to 64 lowercase hexadecimal
  characters; this folder names the answer of that verifier to any other form `malformed`.
- `verifierThatDoesNotKnowTheMember`: the answer of a verifier that does not know the member. It
  tolerates the member, as gateway §1.2a tolerates any signed member it does not know, and the
  signature still verifies: `accepted`.
- `preparationVerifier`: for a receipt a preparation reads, the answer of a preparation verifier given
  the vector's files: here a reading, with its facts, each outcome's status and reason, and the
  session and call of each citation.

`accepted` says that the receipt passes that verifier's checks of its form and its signature. It is
no answer about a session, a seal or a store: a vector holds one receipt and no registry.

## The `callRef` vectors

§5.2, check 1, says of the member: "No check here reads it, so it is held to no form here and changes
no answer: check 2's signature covers it, as every member it retains, and a receipt with it is read as
the same receipt without it would be. A gateway verifier of that release holds it to 64 lowercase
hexadecimal characters; a verifier that does not know the member tolerates it, as gateway §1.2a
tolerates any signed member it does not know, and the signature still verifies."

| Vector | `callRef` | Signature | A verifier that knows it | One that does not | Preparation |
| --- | --- | --- | --- | --- | --- |
| [`call-ref-present`](call-ref/present/) | 64 lowercase hexadecimal characters | `verifies` | `accepted` | `accepted` | `reading` |
| [`call-ref-absent`](call-ref/absent/) | absent | `verifies` | `accepted` | `accepted` | `reading` |
| [`call-ref-malformed`](call-ref/malformed/) | the same 64 characters in upper case | `verifies` | `malformed` | `accepted` | `reading` |

The three receipts are one receipt but for `callRef` and the signature. The malformed member is of
the form but for its case, so it fails only the rule of lowercase.

The three readings are one reading: the same facts, outcomes and citation. The preparations differ
only by the citation's signature, which covers the member. A preparation verifier holds `callRef` to
no form, so the malformed member changes its answer no more than the well-formed one does.

## How they are checked

[`tests/test_receipt_members.py`](../../tests/test_receipt_members.py) holds that:

- the generator writes every file again, byte for byte, and the folder holds the manifest's files and
  no others, each to its SHA-256;
- the repository's two readers, [`tools/dialect_verify.py`](../../tools/dialect_verify.py) and
  [`tools/dialect-verify-ts`](../../tools/dialect-verify-ts/README.md), read each preparation, and
  their reports are equal byte for byte and are the manifest's reading;
- Node's own Ed25519 (`node:crypto`), whose arithmetic is not the generator's or either reader's,
  verifies each receipt alone under the key;
- with `callRef` changed by one byte, removed or added after signing, both readers find
  `acquisition-invalid`, and Node's check fails;
- each answer of a verifier that knows the member is the form rule's, and the table above is the
  manifest's.

No test here runs a gateway verifier: the answer `malformed` is the text's.

The tests that run a reader or Node's Ed25519 need Node 22.18 or later and are reported as skipped
without it.

## How they are written

[`tools/receipt_member_vectors.py`](../../tools/receipt_member_vectors.py) writes the directories and
the manifest. Every expected answer is a literal in it, written from the text before the reader runs.
It forms each receipt and signs it under the key. It asks the first reader only for the `canon`
bytes, the Ed25519 arithmetic and each preparation's recomputation, which it then holds to the
hand-written reading; it stops at the first disagreement. That recomputation checks each signature
on the arithmetic the generator signs with, so the test checks each again with code that shares none.
`python3 tools/receipt_member_vectors.py --check` writes nothing and exits 1 when a file differs.

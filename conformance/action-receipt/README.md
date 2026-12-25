# Action receipt vectors (staged)

This directory holds 27 vectors for the members of an action receipt that the dialect companion's
§10 names ([`spec/dialect.md`](../../spec/dialect.md)): the approval citations
`action.approvals`, the gateway's mark `action.approvalsResolved`, an action's top-level `scope`,
and the dry-run receipt. The format is the reference gateway's, in its `SPEC.md` §1.2a, §1.2b,
§1.2c, §1.4, §3 and §4. Each vector states its expected verdict.

This directory holds the action-receipt members of dialect §10 and the dry-run receipt, in the
forms of the gateway's corpus. [`../receipt-members/`](../receipt-members/) holds optional members
of the dialect receipt (`callRef`). Neither holds the other's.

- **Staged, in no corpus.** No conformance class of this repository reads an action receipt, and
  neither repository verifier does (`tools/dialect_verify.py` and `tools/dialect-verify-ts` read
  acquisition receipts alone). So nothing here runs in this repository's checks but the test that
  holds the files to the digests below, and no claim may cite them. Nothing here changes Core
  `0.6.0`, its schema, its classes or its corpora.
- **Not published with the specification, and in no release bundle.** The site's build serves no
  file of this directory. [`.gitattributes`](../../.gitattributes) marks it `export-ignore`, so no
  `git archive` release bundle carries it, and `-text`, so no checkout converts a line ending and
  changes a vector's bytes.

| File | Shows | Expected | SHA-256 |
| --- | --- | --- | --- |
| [`stores/approvals-cited.json`](stores/approvals-cited.json) | an action citing a single and a standing approval record | `ok` | `e1b6a4c8c14f3bdc5af868e2c49e7cb3a3fbe7ca9e2a37714f58867a11cd8685` |
| [`stores/approvals-digest-uppercase.json`](stores/approvals-digest-uppercase.json) | a citation whose digest is not of its form | `malformed` | `af33526dd5b02762dd5f046ca62240e68585a2de12d3490f46a90e01cbbe46f1` |
| [`stores/approvals-appended-after-signing.json`](stores/approvals-appended-after-signing.json) | a citation added after the receipt was signed | `signature-mismatch` | `b900c0e7772a3fb8cddd09d98ffb5e4138137d820a3620b9b14407b38f2cd49e` |
| [`stores/approvals-resolved.json`](stores/approvals-resolved.json) | `approvalsResolved` beside the citations | `ok` | `eb7ab769f8b51c01a10e766a23a5fd591219dc581b43dc026a4ee16daa3225e4` |
| [`stores/approvals-resolved-false.json`](stores/approvals-resolved-false.json) | `approvalsResolved` of `false` | `malformed` | `4b45d55dbbc833ff4673fe77966405f379301db6018178cb0204f8d45cc447c2` |
| [`stores/approvals-resolved-without-approvals.json`](stores/approvals-resolved-without-approvals.json) | `approvalsResolved` with no citations | `malformed` | `7f41c6faf2b0b430f9ff7deeab603bfe086d710ae194baba85357464489d2a78` |
| [`stores/approvals-empty.json`](stores/approvals-empty.json) | an empty list of citations | `malformed` | `c6a604489574e261b61401871697735773d7400dffc163f81cb0ce56d812e814` |
| [`stores/approvals-nine-entries.json`](stores/approvals-nine-entries.json) | nine citations, one more than the bound | `malformed` | `7dea9330d154f90d33885e770ac636dde2f6d6b8994b816be34a647e4bea63b9` |
| [`stores/approvals-id-given-twice.json`](stores/approvals-id-given-twice.json) | two citations with one id | `malformed` | `b4e51a26034630ab3011289f9d1724708e53b2d3ab9f7daaf7be887128d3bd46` |
| [`stores/approvals-kind-unknown.json`](stores/approvals-kind-unknown.json) | a citation of neither kind | `malformed` | `3932b5f5e8e9a535cb930dd6136c20ea3ab9e09ceec751f7e6b09a481f3d0a82` |
| [`stores/approvals-entry-extra-member.json`](stores/approvals-entry-extra-member.json) | a citation with a fourth member | `malformed` | `9d43b1cd4ed1d463ff96d888a7466276fff42bf644339e6717efe9b6c6a88bf5` |
| [`stores/approvals-id-too-long.json`](stores/approvals-id-too-long.json) | a citation whose id is 129 bytes | `malformed` | `955c0ecc53c41510ba9213af4dbc4a7c61886fde4e59b304e1c35267eddfd153` |
| [`stores/action-scope-salt-without-scope.json`](stores/action-scope-salt-without-scope.json) | an action carrying `scopeSalt` and no `scope` | `malformed` | `a1159c9e8b9a17b897f82c186f943a62219c88ebb2803d8e79aadc3654497ded` |
| [`stores/action-scope-too-long.json`](stores/action-scope-too-long.json) | an action whose `scope` is 129 bytes | `malformed` | `d3edcefac564c6229546525cd2735b65f127a88938f46f1e8ff998f7cdce5008` |
| [`stores/action-scope.json`](stores/action-scope.json) | an action and the acquisition it cites, in one session of a scope | `ok` | `ca75810c8962ff97df68a664ca8226a235c8a5ba69eb723cb9f167755acdc311` |
| [`stores/action-scope-seal-mismatch.json`](stores/action-scope-seal-mismatch.json) | the same session under a seal of another scope | `seal-scope-mismatch` | `a5f0154318209921307ecbb2ec4ca68437ee0a92d774cf75c0ec2f4a3d088f37` |
| [`stores/action-scope-differs-from-its-session.json`](stores/action-scope-differs-from-its-session.json) | an action of another scope than the acquisition it cites, in one session | `seal-scope-mismatch` | `962967423abef4aa0a4d53f5c2905f5975dcacd63ea6e8bd5e7be3fa4e419c0c` |
| [`stores/readback-scope-same.json`](stores/readback-scope-same.json) | an uncertain action and its read-back, both of one scope | `ok`, the observation `action-committed` | `025b6a60c0f0907e5a2b500328726a6ba7d08171ab6977acb3b7da6a84aae11b` |
| [`stores/readback-scope-differs.json`](stores/readback-scope-differs.json) | the read-back of another scope than its action | `action-reconciliation-unresolved`, the observation `action-mismatch` | `4a8ca11773bd66ef41588dee017894861a5e0a73c13a6513b975fbaf78efdea1` |
| [`stores/dry-run-in-place-of-an-action.json`](stores/dry-run-in-place-of-an-action.json) | a dry-run receipt held where an action receipt would be | `malformed` | `a4d1354154ecb3de8fc9497139755170544ff513d87b0618d95709232114e4e2` |
| [`dry-run/dry-run.json`](dry-run/dry-run.json) | a dry-run receipt citing an approval | `ok`; as a receipt, `malformed` | `18db1bc88199fd6007865c7000a35b07605ee287c8be25a9c3149dcfc74e10d9` |
| [`dry-run/dry-run-scoped-resolved.json`](dry-run/dry-run-scoped-resolved.json) | a dry-run receipt of a scope, with `approvalsResolved` | `ok`; as a receipt, `malformed` | `7969c8a5b031e549cd63fac9ea9c0a0fd30f367dc379509ec2955e5043a95861` |
| [`dry-run/dry-run-relabelled-as-action.json`](dry-run/dry-run-relabelled-as-action.json) | an action receipt's members signed under the dry-run prefix | `malformed`; as a receipt, `signature-mismatch` | `dbbb84529a66f0bb50d3773305712f0bf359c7258d1cae1912ac8d8239f18e7f` |
| [`dry-run/dry-run-signed-under-the-receipt-prefix.json`](dry-run/dry-run-signed-under-the-receipt-prefix.json) | a dry-run receipt signed under the receipt prefix | `signature-mismatch`; as a receipt, `malformed` | `e0c7e8db2fe13bde482e297591310b8607e173d9494ded7a19b11c0aa3aedd87` |
| [`dry-run/dry-run-carrying-adapter.json`](dry-run/dry-run-carrying-adapter.json) | a dry-run receipt whose action carries `adapter` | `malformed`; as a receipt, `malformed` | `c697be21b9f3dac49742c3565ccd09f17fbfb27e33126196060585c82c396a6b` |
| [`dry-run/dry-run-carrying-scope-salt.json`](dry-run/dry-run-carrying-scope-salt.json) | a dry-run receipt carrying `scopeSalt` | `malformed`; as a receipt, `malformed` | `a55e5508200acd02a99ac5243e85a1d23ec8cff0e1d03d48e9ddd7412a5849f2` |
| [`dry-run/dry-run-key-mismatch.json`](dry-run/dry-run-key-mismatch.json) | a dry-run receipt whose `keyId` names another key | `key-mismatch`; as a receipt, `malformed` | `dedf90a12bfce48be1320f37b88593798936d9c1e1e75428c2b441e4418d0017` |

Each vector's `note` says what it holds and why it has its verdict.

Three refusals of §10 have no vector yet: a dry-run receipt whose action carries `observedAt` or
`delivery`, and a dry-run receipt whose `alg` is not the pinned key's. An `id` or a `scope` out of
its form is shown by its length alone, not by a code point display policy 1 refuses.

## The form of a vector

`stores/` holds store vectors, in the form of the reference gateway's `corpus/v3/stores/`. Each
holds `name`, its file's stem; `note`; `authority`, the authority the verifier expects; `files`,
each file of the store by its path under the store root, its contents as a string; `registry`, the
registry's bytes, one seal per line; `decisionRecords`, each file of the decision-record directory
by its path under that directory; and `expected`. `expected` holds `ok`, `findings` and
`observations`, the last always stated and `[]` where there are none. A runner writes the files
out, gives a verifier the store root, the registry, the authority and the decision-record
directory, and pins the test key below. It compares `ok` exactly, and `findings` and
`observations` each as a multiset. A `malformed` finding names the receipt's `file` in place of its
`callIndex` (gateway §1.4).

`dry-run/` holds dry-run vectors, in the form of the reference gateway's `corpus/dry-run/`. Each
holds `name`; `note`; `receipt`, the receipt's bytes as a string; `expected`, the verdict of a
dry-run verifier as `ok` and the `status` of each finding; and `asReceipt`, the status a receipt
verifier gives the same bytes held as `receipts/s1/0.json` of a store whose registry is empty,
under the authority the receipt names. A dry-run verifier's report also carries `dryRun: true`.

## How they were made

They were made on 2026-12-25, by a generator written from the gateway's `SPEC.md` text and
independent of both gateway implementations: Python 3.8.20 with `cryptography` 44.0.0. Eleven of
them, the refusals of a citation's form, a scope's form and a dry-run receipt's members and key,
were added the same day, made and checked the same way; the first sixteen were written again byte
for byte. The
generator is not part of this repository. Canonical bytes follow gateway §1.1; every value is
ASCII. Each expected verdict was written by hand from that text, before any verifier read the
vector.

Before they were frozen, each vector was run against the reference gateway's verifier at release
`v0.57.0` (`gateway verify` and `gateway verify-dry-run`) and against its second implementation,
`verify-ts`, at the same commit. Both gave every expected verdict, findings and observations
included. Neither is part of this repository, and nothing here runs them.

Every value is synthetic. A digest is SHA-256 over the bytes the vector shows, or over a stated
label, the text `action-receipt vector: ` and a name. The issuer and subject are of `example.com`.
The scope salts are one byte repeated. The approval records cited are no format: each digest is over
one line of plain text, `synthetic approval record: ` and the record's id and kind.

## The key

Every receipt, dry-run receipt and seal is signed under the gateway's published test seed, which
signs nothing real. It is the key the witness vectors of [`../witness/`](../witness/) are signed
under. The `keyId` of `dry-run/dry-run-key-mismatch.json` names no key: it is the first 32
characters of SHA-256 over the label `action-receipt vector: another key`.

| Key | Seed | Public key | Key identifier |
| --- | --- | --- | --- |
| Ed25519 | `judgment-pack-gateway-corpus-see` (32 ASCII bytes) | `fc9fa9b25640778d85953a5e1b4618cb8223565b6f566f739c73035079d7681b` | `ddb406e95cad582adc111a7d6fbff25d` |

# RFC 0018: The dialect

- Status: Accepted
- Type: Standards track (a companion document of the specification, with a reader conformance class
  and a vector corpus of its own)
- Created: 2026-10-14
- Accepted: 2026-10-15
- Amended: 2026-10-15 (every gateway source shape, in version 2; the unbound source form, in
  version 3; research replay; version 3 as the reference Runner reads it, its two vectors staged;
  the research result contract, binding, reconciliation and fixture lists, issue #171;
  research-stage admission and reader rules, issues #179 and #182), 2026-10-16 (the name an
  unbound operation's record carries; the research vectors staged, issue #190;
  the skipped source's form, issue #189, option A; the class a binding takes, by kind,
  and what each research profile serves, issue #195; the class a Drive selected-file takes,
  issue #197, option A), 2026-10-17 (a page endpoint constraint, issue #199, direction A,
  round 15), 2026-10-18 (traversal spellings in a constrained page path, issue #214,
  option C, round 16), 2026-10-22 (dialect-owned conversions, reconciliation and quality findings,
  issue #170; typed research results, source profiles and retained execution evidence, issue #169),
  2026-11-12 (dialect format 4.0.0, issue #316), 2026-11-13 (format 4.0.0's bounds stated
  once, and a workflow stage's admission of the format, issue #324), 2026-11-15 (recordings of
  formats 4.0.0 and 4.1.0, issue #326), 2026-11-16 (the three adopted for `specVersion` `0.6.0`, and
  format 4.1.0 of RFC 0033 landed as §2.3, issues #326 and #328; the `terraform-file` source kind,
  proposed, RFC 0038), 2026-11-17 (the `terraform-file` kind's readings: a stream's `TF-SIZE`,
  issue #353; a bound on the acquired value, issue #346; a mirror of another shape, issue #347;
  the batch id bound, issue #351; deposed objects, issue #348; and, by the maintainer's rulings,
  the kind in version 3, its first format table, its vectors written by hand, and
  `FACTS-ID-LIMIT` in the registry companion's list; the kind's reading moved to a companion of its
  own, `spec/terraform-file.md`, with its first table's release, `1.0.0`, issue #365), 2026-12-25
  (an action receipt's approval citations, dry-run receipt and scope, issue #391)
- Issue: [#141](https://github.com/Judgment-Pack/judgment-pack-spec/issues/141); the direction it
  serves is [#142](https://github.com/Judgment-Pack/judgment-pack-spec/issues/142)

> **Adoption record.** This RFC is accepted by the single maintainer under the interim review
> regime ([RFC 0009](0009-interim-review-regime.md)), at draft maturity. The maintainer recorded the
> decision on issue [#141](https://github.com/Judgment-Pack/judgment-pack-spec/issues/141) on
> 2026-10-15. The evidence is what Evidence below records: two preparation verifiers agree on the
> nine vectors, the second written from the text alone under a recorded protocol and in another
> language, and the reference Runner's `verify-run` is a third reader of the same bytes. The
> review rounds are recorded on the pull requests that made them and under
> [`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews):
> the proposal's, on [pull request 144](https://github.com/Judgment-Pack/judgment-pack-spec/pull/144),
> as `0018-round-1.md`; the second reader's, on
> [pull request 145](https://github.com/Judgment-Pack/judgment-pack-spec/pull/145), as
> `0018-round-2.md`; the amendment that decided in the text the six choices the readers recorded, on
> [pull request 148](https://github.com/Judgment-Pack/judgment-pack-spec/pull/148), as
> `0018-round-3.md`; and the review of this acceptance, with a written disposition for every
> finding, on the pull request that makes it, recorded under `rfcs/reviews/` as `0018-round-4.md`.
>
> **What lands, and when.** The text under Specification, §§1–14, lands now as the companion
> document [`spec/dialect.md`](../spec/dialect.md), normative for the preparation-verifier reader
> class and for nothing else, beside the released Core `0.2.0-draft`, which it does not change. The
> nine vectors, already in this repository under `conformance/dialect/` and unchanged, stay
> **staged** until the next `specVersion` opens, as RFC 0013's rows and RFC 0017's vectors are: they
> are in no corpus, no claim may cite them, the site does not serve them, and no release bundle
> carries them; they are held to the same repository checks and can be run by hand. When that
> version opens they move into a corpus, normative for the reader class only, and Core §1.1's list
> of normative artifacts gains them. Of the texts Compatibility names for acceptance, they all
> change now except the vectors' corpus, which waits with them: Core §1.1's list gains the
> companion document, its `export-ignore` is removed, the site publishes it as a page of its own,
> and the architecture vision's sentence that nothing in the input-lineage research line is part of
> JPS gains the companion document as a second exception. Until a specification version publishes the vectors, no preparation-verifier conformance
> claim is available: §14 holds a verifier to the vectors published with the version its claim
> names, and no version publishes these. Whether the vectors take a `suiteVersion` of their own
> stays open (Unresolved 6). The paragraphs below describe the draft as it was proposed; the
> companion document is now the normative text, and Core §1.1 makes an RFC informative in any case.
>
> **Departures this acceptance discloses.** [RFC 0000](0000-rfc-process.md) names a comment period
> before acceptance. The maintainer waived it, because the project has no outside readers yet; it
> was not run, and this is a departure from that process, not a formality it has met by another
> route (Unresolved 9). The evidence bar's independence also rests on less than separate
> organisations: both readers are this project's, written by agents of one model, and the first
> reader's author is the text's, with the vectors in view; the second's independence rests on the
> recorded protocol and on its different language (Evidence, "The standing of that evidence").
> And the record of the proposal's review lapsed in one respect, which this pull request mends:
> the round of pull request 144 was recorded only on that pull request, as two comments, and not
> under `rfcs/reviews/`; this pull request copies it, with the rounds of pull requests 145 and 148,
> verbatim, so that all three are in the repository.
>
> **The decision this records.** Issue #141 asked whether the input mapping and the preparation the
> reference Runner defines become part of the specification as a companion document, normative for a
> new reader class, the *preparation verifier*, and for nothing else. The maintainer's decision of
> 2026-10-14, recorded on the issue, names the companion document the **dialect**, not the input
> dialect, and scopes it to every way a pack's facts and evidence are obtained and derived — an
> AI-assisted research recipe, an API call with its request body and header configuration, an MCP
> query, a SQL statement, and the other data integrations the gateway's sources and connections
> admit, each declared and pinned — with the derivations into facts and evidence availability, the
> calculated values with their lineage, and an output side. A reader recomputes what is recomputable
> and holds the rest by its recorded digest, so what a dialect establishes differs by part, and this
> RFC states it per part. Issue #142 records the direction it serves: dialects published in the
> Judgment Exchange. This RFC is the proposal that decision calls for. Taking the format up decides
> where it belongs; it does not accept this text, which becomes normative only when this RFC is
> accepted, by [RFC 0000](0000-rfc-process.md)'s process and under the
> [interim review regime](../GOVERNANCE.md#interim-review-regime).
>
> **What this draft adds, and what it does not.** Three things are added with this draft, none of
> them normative. The text under Specification, §§1–14, is added too as the proposed companion
> document
> [`spec/dialect.md`](https://github.com/Judgment-Pack/judgment-pack-spec/blob/main/spec/dialect.md),
> word for word, so that a second reader could be written from a document of its own. The Runner's
> nine preparation vectors are added byte for byte, **staged**, in
> [`conformance/dialect/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/dialect).
> And a first reader, `tools/dialect_verify.py`, is added, with tests that run it over every
> vector; a second, `tools/dialect-verify-ts/`, written from the companion document alone, followed
> (Evidence). While this RFC is a draft the companion document is normative for nothing: Core §1.1 does
> not list it, the site publishes its text only as this RFC, and no release bundle carries it or the
> vectors (`.gitattributes`, `export-ignore`). That departs from [RFC 0017](0017-checkpoint-witness-statement.md),
> whose companion document was added when it was accepted; the reason is the second reader, which
> [RFC 0000](0000-rfc-process.md)'s evidence bar asks for before acceptance and which is written
> from a document. Nothing here changes Core `0.2.0-draft`, its schema, its four conformance classes
> or either of its corpora, and nothing asks the Runner, the runtime or the gateway to change.
>
> **The source.** The Runner's
> [`docs/MAPPING-V2.md`](https://github.com/Judgment-Pack/judgment-pack-runner/blob/05636eda96a9588279d61a6272625be859a28117/docs/MAPPING-V2.md)
> at commit `05636eda96a9588279d61a6272625be859a28117`, the head of the Runner's pull request 77,
> which publishes the vectors for a second reader; the vectors were copied from that commit, and the
> pull request reached the Runner's `main` as commit `82116bfab7705f74ca3e493c9722dd3831c7418f`,
> with the same files. Its subsection "The canonical form of a
> preparation" is taken up as the normative text, so that `MAPPING-V2.md` can point here when this
> RFC is accepted. Beside it: the Runner's design record for calculated values; the portable
> derivation rule, at the experiments repository's commit `96fa95874bfaa4d5a01c0c111fd8b5b6613c881c`,
> which the Runner vendors; the reference gateway's `SPEC.md` at `v0.15.0` (§1.1, §1.2a, §6) and its
> engine configuration's `decisionPolicy`; and the reference runtime's ADR-0050. "Runner, *name*"
> and "gateway §n" in the Specification mean those documents at those commits.

## Amendment of 2026-10-15: every gateway source shape, and the unbound source form

This amendment changes the accepted text in place, as the gateway amends its records: the
Specification below, and the companion document with it, say what it decided, and the sections
after the Specification say what changed. The status stays Accepted. The maintainer's decisions
are recorded on the pull request that makes it,
[pull request 151](https://github.com/Judgment-Pack/judgment-pack-spec/pull/151), and its review is
round 5 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-5.md` with the maintainer's disposition of each finding; the two findings accepted there
are applied below.

**Where it comes from.** The maintainer's decision of 2026-10-14 on issue
[#141](https://github.com/Judgment-Pack/judgment-pack-spec/issues/141) scoped dialect version 3
from what the drafting of [RFC 0019](0019-exchange.md) surfaced, its unresolved questions 7 and 8:
a published dialect pins the installation its fixtures were recorded under, and neither seed entry
of the Exchange, which read the gateway's Databricks and Azure DevOps connections, sources of shape
`http`, could be prepared. Two parts of that scope are specified here. The third, that an entry of
direction `both` holds two documents, is the Exchange's entry format
([exchange #2](https://github.com/Judgment-Pack/judgment-pack-exchange/issues/2)) and changes
nothing in this document. The Runner's side is
[runner #79](https://github.com/Judgment-Pack/judgment-pack-runner/issues/79), done by the Runner's
pull request 80, merged as `c84e8e64e5d30c835f8d8e6370cd48e2bfd35ee9`: its mapping v2, kept at
version 2, reads a retained record of shape `airbyte`, `mcp` or `http` alike, and it published a
tenth vector, `http-shaped-source`.

**The first decision: every gateway source shape, in version 2.** The scope named the broadening
version 3's. The Runner made it in mapping v2 without a version bump, so the tenth vector's dialect
and its preparation both carry `version` 2; and this document's version 2 is the Runner's mapping
v2 byte for byte (§2). The maintainer decided that version 2 follows it. An `operation`'s profile
may be of shape `airbyte`, `mcp` or `http`; the record's `acquisition.shape` must be the profile's,
as §5.2 already held; and what the request must be follows the shape (§4.1). For `mcp` it is the
tool call `{tool, arguments}`, as before. For `http` and `airbyte` it is the request the gateway
source of that shape takes, as its adapter or connection defines it — `adapter-http`'s `{method,
path, query, body}`, as the tenth vector carries one; a connection's `{connection, revision, read,
…}`; `adapter-airbyte`'s stream read — held to being an object, to the template rules every request
has and to the receipt's commitment to it, and not to a set of members; under `adapter-http`, a
`query`, when present, is an object of string templates. The shape `airbyte` is defined and not
claimable: that adapter answers every read with a page, a paged acquisition is refused, and so no
`airbyte` vector exists. The maintainer decided the widening of `http` and `airbyte` on 2026-10-15,
before this amendment's review round, in place of a fixed `{method, path, query}` form that
admitted neither `adapter-http`'s `body` nor the gateway's connections (Unresolved question 12).
The derivations, the calculated values, the lineage, the canonical form and the digest are those of
every shape: the Runner's pull request 80 showed that a preparation's bytes do not depend on its
source's shape, and the tenth vector's preparation has the form of the other nine.

**The second decision: the unbound source form, in version 3.** A dialect may be published
unbound: its `operation` names, in place of a profile's id and digest, the catalog platform and
operation it is read through, the shape that serves it and the record it is written against
(§4.4). A binding document, closed and digested as every document here is, maps each unbound source
by its name to a profile of the installation's gateway. The bound dialect is a document of version
3, and its digest is what a preparation of it records; the published dialect's digest, an Exchange
entry's `dialect.digest` (RFC 0019 §3), is the unbound one's. A reader given an unbound dialect and
its binding document verifies the bound form, and a fixture of an unbound dialect carries the
binding document it was recorded under. What the form establishes is nothing beyond version 2's:
the binding document is the installation's statement of which profile each source was bound to. A
preparation commits the bound dialect, its profile assignments included, under the installation's
own key when a record binds the preparation; it commits neither the binding document's digest, nor
the published dialect's digest, nor the catalog names the binding removes, so a record cannot name
the published identity (Unresolved question 13; review round 5, finding 2). Version 3 keeps the
four kinds of §4.3. No Runner reads version 3, so none records a bound dialect's digest yet, and no
vector holds the form: it is defined, and not claimable, as the staging README says.

**What changes for a reader of version 2.** This changes accepted text of version 2 in two
ways: a compatible extension of the record kind to every adapter shape, and one restriction (review
round 5, finding 1). The extension: every version-2 dialect that was well-formed stays well-formed,
the nine vectors are unchanged with their answers, and what is new is read only where it was
refused before, an `operation` under a profile of shape `airbyte` or `http`. The restriction: a
receipt that attests a page (`E.acquisition.pageItems`), of any shape, is `acquisition-invalid`
(§5.2). It changes one answer the accepted text gave, and only one: a signed acquisition of shape
`mcp` whose receipt carried `pageItems` was a reading, and is refused now. The rule stays, because
the reference Runner has never prepared a paged acquisition, so no preparation over one exists to
verify, and no vector holds one. A dialect of version 3, which a
verifier refused as `input-malformed`, is refused by one that does not read version 3 as
`version-unread` (§11). And one rule is narrower than the Runner's: the Runner holds a request under
a profile of shape `http` to the template rules alone, and this text holds a `query` under a profile
whose adapter is `adapter-http` to string templates as well (§2, §4.1).

**The evidence.** Both readers read version 2's `operation` of shapes `airbyte`, `mcp` and `http`
now, and both refuse version 3 as `version-unread`, naming the unbound form, and take no binding
document. Both extensions were written by one author, from the text, on the pull request that makes
this amendment; both readers recompute the tenth vector's preparation byte for byte and give it the
answer the manifest records, a reading whose binding `matches`, as the Runner's `verify-run`
reports. The second reader's recorded independence covers the text as accepted on 2026-10-15; the
extension's implementation in both readers is one author's, so for the extension the two readers'
agreement is not independent. A reader by another author, written from the text, can close that
later.

**What it leaves open.** Unresolved questions 1 and 2 are updated, and 10 to 12 added: a vector of
shape `airbyte`; a vector of the unbound form, which needs a Runner that reads version 3 and binds a
dialect at import; the requests of `http`-shaped sources that are not `adapter-http`'s, resolved
by the maintainer's decision of 2026-10-15; and, added with 13 after review round 5, whether the
published dialect's and the binding document's digests should be carried in the committed form.
The `research`, `http`, `sql` and `web` kinds still have no preparer.

## Amendment of 2026-10-15: research replay

This amendment records the maintainer's decision of 2026-10-15, filed as issue
[#161](https://github.com/Judgment-Pack/judgment-pack-spec/issues/161), on
[pull request 164](https://github.com/Judgment-Pack/judgment-pack-spec/pull/164). Its review is
round 6 of this RFC, `0018-round-6.md`; the maintainer accepted all seven MEDIUM and five LOW
findings, applied below. The status stays Accepted.

A `research` source's acquisition is the research record `R` the caller assembles, carried as
`response.result`. Its `responses` array retains the AI connection's answers and the web reads
retained with it, each with its own profile reference, request, result, receipt and salts. The
verifier checks each response under its own trusted profile and over its own request, including
times and sessions, in the record's order. The record's own receipt and salts are present when it
came back through a gateway source, and absent otherwise. The read applies to `R`. Membership and
order are the caller's assertion; a missing named response is `acquisition-missing`, and a failed
digest or receipt check is `acquisition-invalid` (§4.3, §5.2, §11). Round 9 removes this round's
finding for an unnamed retained response: the acquisitions' form has no place for one.

The recipe's `question`, `constraints`, `model` and `evidence` are recorded in the dialect and
under its digest, never re-executed. The model's and the connection's names are recorded and
checked against nothing a verifier is given. No model output is produced or compared. Every
retained response's citation, then the record's own when present, enters `cites` and version 3's
lineage member `receipts` (§9). A page cited by URL alone is no retained response; the claim it
supports is the answer's say (§13). At most 64 responses are retained per research source (§12).
The later research-contract amendment adds profile compatibility checks for declared model and
capabilities; this round's replay rule and its limits on what verification establishes remain.

The research replay rule and fixture layout are fixed, and marked as positions no vector decides;
§11 states the layout in the staging README's terms, with the expected answer in the staging
manifest. No vector is added, and the Evidence is unchanged. The first fixture waits for a
preparer of the `research` kind (Unresolved questions 1–3 and 14).

## Amendment of 2026-10-15: version 3 as the reference Runner reads it

This amendment records the maintainer's decisions of 2026-10-15 on
[pull request 167](https://github.com/Judgment-Pack/judgment-pack-spec/pull/167), which stages the
Runner's eleventh and twelfth vectors and extends both readers to version 3. Its review is round 7
of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-7.md` with the maintainer's disposition of each finding; the seven findings accepted
there are applied below. The status stays Accepted.

**Where it comes from.** The reference Runner reads version 3 since its pull request 83, merged as
`89cf44109ad3a9862ab0386811bef63d8a9a1657` and released in `v0.12.0`
([runner #82](https://github.com/Judgment-Pack/judgment-pack-runner/issues/82)). It prepares an
`operation` of version 3, bound or unbound and bound at import through a binding document the
operator supplies, and a `selected-file`, as it prepares version 2's, and it refuses `http`,
`sql`, `web` and `research` by name. It published two vectors of version 3: `version-3-bound`, the
calculated run's dialect written as version 3, and `unbound-bound-at-import`, a dialect published
unbound with its binding document and the bound dialect the Runner made of them. Both are staged
here byte for byte, and both readers give each a reading whose binding `matches`.

**The first decision: the text says what is now so.** Sentences that said no Runner reads version
3, no preparer writes it and no vector holds it are corrected to the present: §2, §4 (its table and
what the staged vectors exercise), §4.3, per kind (`operation` and `selected-file` are prepared;
`http`, `sql`, `web` and `research` are refused by name, and no vector holds them), §4.4 (the
Runner writes the form, and one vector holds it), and the companion document's Status. §14's claim
form admits a claim of dialect version 3 beside version 2. No rule a reader applies changes with
these sentences.

**The second decision: version 3 is written one way** (§2). `provider`, `facts` and `evidence` are
members of version 2 alone: a document of version 3 that names one is refused, `input-malformed`.
And version 3 is held to the Runner's encoding rule: a member its encoding leaves out when empty —
`sources`, `unmapped` and `unmappedEvidence` written as `[]`, the case's and a source's `parameters`
and `admits`' `facts` and `evidence` written as `{}` — is refused written empty, since the Runner
keeps a document of version 3 only as its encoding writes it. Every other member written empty is
read, as the Runner reads it: `admits`, a copy's arrays, and the kinds' members, `query`, `body`
and `headers` among them (review round 7, finding 2, which corrected a first list that was not the
Runner's). This changes no answer a vector gives. Before this pull request no verifier read version
3, so no answer an accepted text gave changes either. No vector decides either refusal.

**The review's findings, applied.** Round 7 found that the text and both readers differed from the
Runner in two rules more, and the maintainer decided both as the Runner has them. `cites` is
ordered by `callIndex` in versions 2 and 3 alike (§9.1), as the Runner writes it; the order in
`sources` the first draft of this amendment gave version 3 stays the rule of a preparation with a
`research` source, that kind's own, which no vector holds. And a copy's `facts` and `evidence` are
both required, in every version (§6.2), as the Runner requires them ("copy requires facts and
evidence arrays"). That changes one answer the accepted text gave: a copy that left an array out
was read, and is refused now; the Runner has never read one, so no preparation over one exists. The
round found three refusals more that the text already gave and the readers did not make, now made
by both: a binding document supplied as `null` (§4.4, §11); more than 64 retained responses in a
research record (§12), counted before any form; and a `research` source's acquisition held to its
own form (§§4.3, 5.2), its envelope admitted without a receipt and salts of its own, one of the two
alone refused, and the research record and each retained response held to their forms before the
kind is refused as unread.

**The third decision: two readings, recorded.** Where the text names a member of a version-3 kind
without its form, both readers take one reading, and no vector holds it (Evidence, "What writing
the readers found"). The member definitions are unchanged.

**The evidence.** Both readers' version-3 reading, the two refusals above among it, was written by
one author, who had read both, from the text. For the eleventh and twelfth vectors, as for the
tenth, the two readers' agreement is that author's and not independent. Unresolved question 11 is
resolved, and question 2 updated.

## Amendment of 2026-10-15: the portable research contract

This amendment records the maintainer's four decisions on
[issue #171](https://github.com/Judgment-Pack/judgment-pack-spec/issues/171), on
[pull request 173](https://github.com/Judgment-Pack/judgment-pack-spec/pull/173),
**RFC 0018: portable research contracts**. Its review is round 8 of this RFC, recorded as
[`0018-round-8.md`][round-8] under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews),
with the maintainer's disposition of each finding, as round 7 is recorded there. All seven
MEDIUM and five LOW findings are accepted and applied below. The status stays Accepted.

[round-8]:
  https://github.com/Judgment-Pack/judgment-pack-spec/blob/main/rfcs/reviews/0018-round-8.md

**Where it comes from.** The evidence is the maintainer's review of the Desk's GTM recipe
([issue #171](https://github.com/Judgment-Pack/judgment-pack-spec/issues/171)), dated 2026-10-15:
requested fields, acquisition requirements and their derivation must travel with a recipe, while
connection identifiers and workspace state belong to the installation. The
requested fields and typed observations described there motivate §4.3, not an import of the
Desk's workspace schema. The Desk's `web/src/research/ledger.ts` ([source][desk-ledger]) at commit
`6b8a46c` retains search and page requests, exact responses, receipts and excerpts, and
distinguishes retrieval time from a page's claimed dates. Its `web/src/research/run.ts`
([source][desk-run]) at the same commit traces citations to retained excerpts and writes a
`researchRecord` with source responses and citations. Those files are evidence of retention and
citation handling; they do not implement this result contract or a
company/person workflow. The Runner's `docs/MAPPING-V2.md` at `89cf441`, "Dialect version 3",
supplies the operation binding model extended here and still refuses `research` by name.

[desk-ledger]:
  https://github.com/Judgment-Pack/judgment-pack-desk/blob/6b8a46c/web/src/research/ledger.ts
[desk-run]:
  https://github.com/Judgment-Pack/judgment-pack-desk/blob/6b8a46c/web/src/research/run.ts

**The four decisions.** The result contract is an ordered, bounded `fields` declaration, with
six exact encodings and a per-field answer in `R.fields`: required means an answer entry, not a
fabricated value, and found and conflicting observations cite retained responses (§4.3). The
binding form publishes a model and capability requirements, then assigns generated AI and web
profiles by id and digest; incompatible declarations give `profile-mismatch` (§4.4, §5.1).
Reconciliation keeps §8.1's prohibition of overlapping targets and gives a research rule one
bounded form for reading earlier research results, with declared precedence and treatment of
missing, stale and conflicting observations (§6.4). Finally, §11 gives two fixture lists, a
GTM company/person pair and work-item triage, including binding and retained-response changes
and the selected parent/child case of [RFC 0020](0020-workflow.md) §11; none is recorded.

The result and binding members enter the dialect's canonical digest; the preparation still
commits the bound document alone. Profile capability declarations enter profile digests, while
field entries and their citation indices enter the research record's bytes. Without a receipt
for that whole record, an unread field can change without changing the preparation; the text
states that limit. Version 3's one-spelling rule, operation binding and the preparation's form
stay unchanged. Every new refusal uses an existing code, and every new maximum is finite.

This resolves the dialect's research binding question deferred by issue #160 (Unresolved
question 15). RFC 0020's round 2 ([judgment-pack-spec#177][workflow-round-2]) has since admitted
a research stage under its §4 once a Runner pins the stage's release form and encoding
([judgment-pack-runner#88][research-preparer]); until then none can be frozen or verified.
Its version-1 operation construction and required two-stage demonstration remain, with a research
recording beside them. Its stage outputs still come from prepared facts, and its selected payload
projects into the next case under its own rules; no workflow or record-collection member is added
to a dialect.

The replay mechanism adopted in pull request 164 remains: verification replays retained
responses under the profiles then bound and never asks a model or the web again. `evidence`
keeps its accepted form, an array of non-empty strings. Three answers the accepted text gave
change. A research source of pull request 164's form without `fields` or `capabilities`,
previously well-formed, is now `input-malformed`. A research record without `fields`, previously
well-formed, is now `input-malformed`. A retained response through a trusted but unassigned
profile, previously read, now gives `profile-mismatch`.

Section 13's table is reformatted as a list, with the text unchanged but for the `generated`
item. The new profile checks compare declared model and capabilities; they establish neither
which model actually ran nor that its answer is right (§13). No Runner prepares this kind,
and no research vector exists.
The readers followed in the pull request for issue #176, as pull request 167 followed 164: both
read this contract since, extended by one author who had read both. This amendment changes the
contract and fixture plans only.

## Amendment of 2026-10-15: research stages and reader rules

This amendment records the maintainer's decisions on
[issue #179](https://github.com/Judgment-Pack/judgment-pack-spec/issues/179) and
[issue #182](https://github.com/Judgment-Pack/judgment-pack-spec/issues/182), on
[pull request 183](https://github.com/Judgment-Pack/judgment-pack-spec/pull/183),
**RFC 0018: research stages and reader rules**. Its review is round 9 of this RFC;
the cross-vendor adversarial review follows, run by the coordinator, with the maintainer's
disposition of each finding on that pull request, to be recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-9.md`. The status stays Accepted. The Specification and companion are amended equally.

**The five decisions.** Issue #179 brings §11's fixture 8, question 15 and the round-8 paragraph
above into agreement with RFC 0020's round 2 ([judgment-pack-spec#177][workflow-round-2]): a
research stage is admitted under its §4 once a Runner pins the stage's release form and encoding
([judgment-pack-runner#88][research-preparer]). Until then none can be frozen or verified. The
research recording is beside the two-stage operation demonstration, not in place of it.

Issue #182 item 1 corrects §4.3's account of the four proposed kinds: both repository readers
read `research` since
[judgment-pack-spec#181](https://github.com/Judgment-Pack/judgment-pack-spec/pull/181); no
preparer writes any of the four, and no vector holds one. Neither repository reader reads `http`,
`sql` or `web`: each holds one to its form and refuses it as `kind-unread`; the reference Runner
refuses all four by name.

Issue #182 item 2 closes §6.4's condition pointers to a named field entry, its `status`, and its
`value` or `values`, including descendants of `/value` or `/values`. The source must be listed
in the read's `sources`, and the field declared by that source; for `/current`, the field must
be declared by this source. Any other condition pointer is `input-malformed`. The Evidence's
recorded reading becomes the rule and is removed from that list; neither reader's answer changes.
Claim `from` pointers keep their own closed set and guards; this decision widens neither.

Issue #182 item 3 removes the finding for a retained response that `R` does not name: the
acquisitions carry exactly the responses `R` names, by form (§4.3, §5.2). A named response whose
result bytes are missing is still `acquisition-missing`. `acquisition-unexpected` stays in §11's
findings: §5.2 still uses it for an acquisition member for a skipped source, a `local-file`
source or no source. Section 9.5's canonical form is unchanged, and no code is retired.

Issue #182 item 4 decides receipt form before time and session checks (§5.2, §11): a `servedAt`
or `observedAt` that is not a string with an instant, or a malformed `callIndex` or `sessionId`,
is `acquisition-invalid`. `acquisition-stale` names only a present instant outside the window;
`acquisition-sessions` names only a well-formed session set that fails §5.2's session rule.
`sessionId` is a string, not held to the gateway's token form, as both readers already read it.
The rule holds operation receipts, every retained research response and the record's own
receipt when present. No vector decides these receipt cases.

**What changes for a reader.** The closed condition list decides a choice both readers had
already made; removing the impossible response case adds no acquisition form. The receipt rule
changes three accepted answers in versions 2 and 3: a time that is not a string, a string with no
instant, and a malformed `callIndex` or `sessionId` now all give `acquisition-invalid`; no vector's
answer changes. The Evidence records the reader corrections that follow separately. No reader
is changed here, no fixture is recorded, and no vector or conformance claim is added. Rounds 6–8's
replay, binding and preparation forms remain: verification calls neither a model nor the web,
and a preparation commits the bound dialect alone (§4.4, §13).

## Amendment of 2026-10-16: the name an unbound operation's record carries

This amendment records the maintainer's decision of 2026-10-16 on
[issue #184](https://github.com/Judgment-Pack/judgment-pack-spec/issues/184), on
[pull request 188](https://github.com/Judgment-Pack/judgment-pack-spec/pull/188). Its review is
round 10 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-10.md` with the maintainer's disposition (no finding at any severity). The round-9
record, which pull request 183 named and did not carry, is carried here as `0018-round-9.md`. The
status stays Accepted. The Specification and companion are amended equally, in §4.4, and nothing
else changes.

**The decision.** Option A: the `record` of an unbound `operation` source is the program's name, as
an installation's profile names it in `adapter.name` and as the receipt the gateway writes carries
it, and never the name of a catalog's result contract. The gateway's catalog version 4
([judgment-pack-gateway#280](https://github.com/Judgment-Pack/judgment-pack-gateway/issues/280))
carries that program beside each source contract, under the member `adapter`, for the sources of
shape `airbyte`, `mcp` and `http`, and omits it for its two `command`-shaped sources; an authoring
tool copies the `adapter`, never the contract's `record`. No vector changes: the staged vector
`unbound-bound-at-import` already carries `record: "adapter-http"`.

## Amendment of 2026-10-16: the research vectors staged

This amendment records the staging of the reference Runner's twenty-six research vectors for
[issue #190](https://github.com/Judgment-Pack/judgment-pack-spec/issues/190), on
[pull request 191](https://github.com/Judgment-Pack/judgment-pack-spec/pull/191). Its review is
round 11 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-11.md` with the maintainer's disposition (two MEDIUM, both applied). The status stays
Accepted. The Specification and companion are amended equally.

**Where they come from.** The reference Runner prepares `research` since its pull request 97,
merged as `4352763e22489ca80ffbf5df338b7e7cb61319e2` and not yet released
([runner #88](https://github.com/Judgment-Pack/judgment-pack-runner/issues/88)). Its twenty-six
research vectors are the runs of §11's two examples, `gtm-company-person` and `work-item-triage`,
thirteen of each, recorded from a stand-in of a gateway: each a dialect of version 3 published with
its research sources unbound and bound at import to AI and web profiles of class `generated`. They
are staged byte for byte beside the twelve, which the Runner's run wrote again unchanged, and both
readers give each the answer the staged manifest records: a reading whose binding `matches` for
twenty-two, `preparation-differs` for the two `changed-binding-old-preparation`, and
`acquisition-invalid` for the two `changed-response`.

**The rule: a recorded preparation** (§11). The two `changed-response` vectors carry a value of the
Runner's manifest the staging harness did not know, `retained: "recorded"`: their inputs were
changed after the run, so that no preparation can be computed from them, and their
`preparation.json` is the preparation the run recorded, held fixed, which the export retains. §11
said that a fixture's `preparation.json` holds what the verifier must compute, and item 7 that a
`changed-response` fixture holds "the independent expected preparation fixed". One sentence now
says that a fixture whose inputs were changed after the run, so that no preparation can be computed
from them, holds instead the preparation the run recorded, and expects the finding the change
gives. That is what a fixture holds; no answer a verifier gives changes. The staging README defines
the value, and the repository's tests hold such a vector's `preparation.json` to the Runner's digest
as it is, recompute nothing from its inputs, and require each reader's finding.

**The text says what is now so.** Sentences that said no Runner prepares `research`, that no
vector holds it and that its first fixture waits for a preparer are corrected to the present:
§4.3, of the four kinds and of the research kind's claimability; §8.2, whose generated influence
the research vectors hold through a source's class and through no source parameter; §9.1, whose
research rule for `cites` no vector tells apart from the `callIndex` order, since in the research
vectors the two orders are one; §11, of the fixture layout, whose "(No vector decides this.)" is
withdrawn, and of the fixture lists; and the companion document's Status, which counts
thirty-eight vectors from four Runner commits. And §11's sentence on what `preparation.json`
holds names the fixture's instant, the `verifiedAt` of the preparation it holds, where it said
"its `verifiedAt`": a wording change, taken from the review's confirmations. No rule a reader
applies changes with these sentences.

**What the staging found.** The two `changed-binding-old-preparation` vectors retain the first
installation's preparation, recorded a second before the vector's run, so that a verifier given it
recomputes at that earlier instant, and `preparation.json` is the recomputation at the vector's
own. The repository's tests recompute those two at the vector's `verifiedAt` by giving each reader
`preparation.json`; the answer, `preparation-differs`, is given on the retained preparation.

**The evidence.** Neither reader was changed to read the twenty-six: both read `research` since
pull request 181, by one author who had read both, before the Runner recorded them. Each recomputes
every preparation that can be recomputed byte for byte and gives every vector the staged manifest's
answer, and the cross-reader test holds their reports on every vector equal, byte for byte. The
two readers' agreement is that author's. At round 11 no skipped-source vector was recorded
([issue #189](https://github.com/Judgment-Pack/judgment-pack-spec/issues/189)); round 12 stages it.

## Amendment of 2026-10-16: the skipped source's form

This amendment records the maintainer's decision on
[issue #189](https://github.com/Judgment-Pack/judgment-pack-spec/issues/189), option A, on
[pull request 194](https://github.com/Judgment-Pack/judgment-pack-spec/pull/194): the Specification
and companion take the Runner's form in §§9.2–9.3, the skipped outcome keeping its five-member
claim and status `unknown`, each of its lineage entries having status `unknown`; `dependencies`
lists all declared source parameters in parameter-name order, including those that have a value,
for every source that declares one, acquired or skipped, and is absent for the case, a local file
and a source that declares none. Both readers follow, and the thirty-ninth vector,
`skipped-source-dependency-unavailable`, is staged byte for byte from the Runner's `main` commit
`ed1bc2a7a02b7475e96178915c36df412e536314`, pull request 105, with a reading whose binding
`matches`; no Runner change is needed, and the status stays Accepted. A reader of the accepted
text answered `preparation-differs` on the Runner's skipped-source bytes and now gives a reading,
and the old form now gives `preparation-differs`.
A vector of an acquired dependent source is asked of the Runner in
[judgment-pack-runner#107](https://github.com/Judgment-Pack/judgment-pack-runner/issues/107).
Its review is round 12 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-12.md` with the maintainer's disposition of each finding (one HIGH, one MEDIUM, four
LOW, all applied).

## Amendment of 2026-10-16: the class a binding takes, by kind

This amendment records the maintainer's two decisions on
[issue #195](https://github.com/Judgment-Pack/judgment-pack-spec/issues/195), on
[pull request 196](https://github.com/Judgment-Pack/judgment-pack-spec/pull/196).
Its review is round 13 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-13.md` with the maintainer's disposition of each finding (one HIGH, one MEDIUM and
nine LOW, all applied).
The status stays Accepted. The Specification and companion are amended equally.

**The first decision.** Section 5.1 states which class a binding takes, by kind, with references
from §§4, 4.4 and 8.2: an `operation`, of any shape §4.1 admits, takes its profile's class,
`record` or `generated`; every research capability binding takes `generated`; a `web`-kind binding
is `record`. A profile of the other class on a research or `web` binding is `profile-mismatch`.
The research refusal was §4.4's and is now stated once in §5.1; the `web` refusal is named here
for the first time. This round does not decide the file kinds' classes (§4's table and §4.2).
The divergence between §4's table and the Runner's `record`-only admission for Drive is filed as
[issue #197](https://github.com/Judgment-Pack/judgment-pack-spec/issues/197).
Round 14 decides it, option A. The profile's class remains the installation's classification of
its channel, and a binding takes it only where its kind admits it.

**The second decision.** The profile assigned to `answer` serves the model's answer; a profile
assigned to `search` or `page` serves the web reads retained with the answer — the links found,
the pages read — retained in the research record (§§4.3, 5.2), all `generated` for that binding.
This corrects what each profile serves and adds no research rule.

**What changes for a reader.** The readers are unchanged: both already refuse a `record` profile
on a research capability binding as `profile-mismatch`. No reader reads the `web` kind and no
Runner prepares it; §5.1 marks its refusal as a position no vector decides, and §4.3 and
Unresolved question 2 ask its first reader and a future Runner vector to hold that check.
No vector is changed or claimed. Rounds 6–12's replay, binding and preparation rules remain;
the preparation commits the bound dialect alone, and verification establishes no answer's truth
(§13). RFCs 0020 and 0021 are unchanged.

## Amendment of 2026-10-16: the class a Drive selected-file takes

This amendment records the maintainer's decision on
[issue #197](https://github.com/Judgment-Pack/judgment-pack-spec/issues/197), option A, on
[pull request 198](https://github.com/Judgment-Pack/judgment-pack-spec/pull/198).
Its review is round 14 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-14.md` with the maintainer's disposition of each finding (six LOW, five applied and
one noted).
The status stays Accepted. The Specification and companion are amended equally.

**The decision.** A `selected-file` of provider `google-drive` requires a `drive` input profile
of class `record`, and its binding is `record` (§§4, 4.2 and 5.1).
A profile of class `generated` bound to it is `profile-mismatch` (§5.1).

The reference Runner already enforces this rule. Neither repository reader reads this kind,
and no vector holds it; §5.1 marks the rule as a position no vector decides, and Unresolved
question 1 lists it. No reader changes, and no vector is changed or claimed.

## Amendment of 2026-10-17: a page endpoint constraint

This amendment records the maintainer's decision on
[issue #199](https://github.com/Judgment-Pack/judgment-pack-spec/issues/199), direction A, on
[pull request 207](https://github.com/Judgment-Pack/judgment-pack-spec/pull/207): an input
profile may constrain each receipt's endpoint instead of pinning one exact endpoint. It is
round 15. The status stays Accepted. The Specification and companion are amended equally.
Receipts stay exact. Profiles without the new member keep their form, digest and meaning, and
all forty-one staged vectors and both readers' answers on them stay unchanged.

**The member and its admission.** Section 5.1 adds `endpointScope`, an ordered array of distinct
endpoint prefixes, wholly digested. `endpoint` stays present as `null` so the two endpoint
rules cannot conflict. Only `adapter-web` of shape `http` admits it: generated page profiles
for research, and record profiles for `web`, whose parameter URL has the same need. A research
declaration on such a profile is page-only. Search and answer pin fixed provider endpoints;
allowing them a variable endpoint would widen a different channel without evidence. Misplaced
members are `input-malformed`; incompatible bindings are `profile-mismatch`. No version member
is needed: old readers already refuse an unknown member. Dialect selectors and the named
artifact identities of RFC 0021 stay as they are. (No vector decides this.)

**The grammar and identity.** Prefixes restrict the Gateway's remote-server URL form to
`https`, port 443 and named hosts, admitting an empty port as port 443. DNS-style labels exclude
literal addresses and ambiguous numeric hosts; they do not establish public addresses. Hosts
must be equal ignoring ASCII case; an absent port, `:443` and `:` followed by nothing denote
port 443, so the Gateway needs no new normal form. Paths compare as written, with segment
boundaries and explicit trailing-slash behavior. Literal and percent-spelled dot segments are
refused; other escapes are never decoded. Silent URL-library normalization, host suffix matching
and arbitrary glob syntax are declined because they obscure which signed bytes meet a reviewed
constraint. (No vector decides this.)

**The reach.** The explicit entry `https://*` admits any origin of that page form only on a
`generated` profile, which only a research `page` assignment takes. A `record` profile may not
admit every page because its class must hold a channel the installation reviewed. A company's
origin is not known when an installation reviews its profile; a finite origin list alone
cannot serve that case. This spelling still refuses HTTP, non-default ports and IP literals.
It does not prove that a host is public: the Gateway must enforce connection policy at the
connection, including redirects and name resolution. Per-case narrowing is deferred. A recipe
cannot portably require the case's company origin under a wider profile; arbitrary recipe
`constraints` supply no such check. A later round must define the narrowing's form, commitment
and replay before it can be relied on. (No vector decides this.)

**The URL and admission.** Check 3 holds the signed final endpoint, after followed redirects and
with its query removed. A final redirect target outside the scope is `acquisition-invalid`.
Offline verification does not hold the requested URL or intermediate hops to the scope: the
retained provenance is adapter-specific, and `statement` is committed, not in the clear.
Check 4 still detects an altered retained request. This keeps receipt replay independent of
an undocumented adapter result schema. A preparer must check the requested URL before sending
it, removing only its query for comparison, and fail `acquisition-invalid` before acquisition
when it cannot match. A fixed `web` URL that cannot match gives `profile-mismatch` at binding;
a parameter URL waits for resolution. Research has no fixed page URL to reject at binding.
Section 11 places the form, binding and receipt checks in its existing order.
(No vector decides this.)

A stable page-provider endpoint and a finite inventory of exact profiles are declined for
this round: neither describes existing `adapter-web` receipts over discovered page URLs.
When round 15 was written no vector decided the new rule; the six staged since decide the parts
the marked positions name. Both repository readers implement it, with tests made
from altered copies of a staged research vector. Those tests are reader controls, not vectors
or independent implementation evidence. The reference Runner's preparation and offline replay
were follow-ups, with the issue's required evidence to be recorded as vectors: two different
public page URLs acquired during one research source; replay on a second installation without
network; refusal of an out-of-scope endpoint, a changed profile constraint, a mismatched redirect
target and an altered request; existing exact-endpoint profiles and historical receipts unchanged.
The six staged vectors record that evidence over synthetic pages that a stand-in served inside the
test; no other page was read.
The Gateway keeps exact final endpoints and its connection policy; no normal-form change is
required. The Desk's review and registration of a constrained profile remain
[desk #423](https://github.com/Judgment-Pack/judgment-pack-desk/issues/423).
Its review is round 15 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-15.md` with the maintainer's disposition of each finding (one HIGH, two MEDIUM and
four LOW, all applied).

## Amendment of 2026-10-18: traversal spellings in a constrained page path

This amendment records the maintainer's decision on
[issue #214](https://github.com/Judgment-Pack/judgment-pack-spec/issues/214), option C, on
[pull request 215](https://github.com/Judgment-Pack/judgment-pack-spec/pull/215). It is
round 16. The status stays Accepted. The Specification and companion are amended equally.

**The decision.** Round 15's constrained page form (§5.1) refuses two more spellings, and §13
says what a scope still cannot hold. A path with an escaped slash or backslash anywhere in it,
`%2f`, `%2F`, `%5c` or `%5C`, is outside the form. So is a path with a segment whose part
before its first `;`, `%3b`, `%3B`, `%3f`, `%3F`, `%23` or `%00`, whichever comes first, is a
dot segment, one or two tokens each `.`, `%2e` or `%2E`: `..;x`, `.;`, `%2e%2e;`, `..%3bx` and
`.%00` are refused. The rule is stated as round 15's is, on the path as written, without
decoding it. Every other escape stays literal bytes and supplies no segment boundary.
(No vector decides this.)

**Why.** Round 15 split a path at literal `/` only and kept every other escape as literal
bytes. Its readers agree on every answer, but a URL as written can differ from what a server
serves for it. A server that decodes `%2f` reads `/guides/%2e%2e%2fadmin` as `/guides/../admin`.
A server that drops `;` parameters reads `/guides/..;/admin` the same way. Round 15 admitted
both under the prefix `/guides`, so a server could serve a page from outside the prefix while
the receipt showed the URL inside it. A cross-vendor clean-room audit of the Desk's admission
check, which follows the text, found it. Each escaped delimiter is refused after a dot segment
for the same reason as a literal `;`: a server that decodes it reads a parameter or the end of
the path. A decoded `%3b` or `%3B` begins a parameter, which a server may then drop. A decoded
`%3f` or `%3F` begins a query, and a decoded `%23` a fragment, so the path ends there. A
decoded `%00` ends the path for a server that reads it as a string's end. In each case the
dot segment before it is what the server serves. The refusal fails closed. A page whose path
carries an escaped slash or backslash cannot be read under any scope, the wildcard included; a
research run that discovers one fails at admission. Only an exact-endpoint profile naming that
URL reads it.

**Where it applies.** The form is round 15's, so the refusals hold wherever that form does: for
every scope entry and every endpoint, at admission before acquisition and at check 3 (§§5.1,
5.2). A profile whose scope entry carries a refused spelling is `input-malformed`, as any
malformed entry is. A requested URL whose path carries one fails admission as
`acquisition-invalid` before acquisition. A `web` source's literal `url` carrying one is
`profile-mismatch` at binding. A receipt whose final endpoint carries one fails check 3 as
`acquisition-invalid`. A `;` or an escaped delimiter on any other segment stays admitted, and
so does a dot segment after a segment's first delimiter. (No vector decides this.)

**What remains.** Section 13's entry for an acquisition under a constrained page profile now says
that the scope holds the URL as written, not what a server serves for it. No finite list of
spellings covers every server's normalization. Double encoding such as `%252e`, an overlong
UTF-8 dot such as `%c0%ae`, a full-width dot or solidus (`%ef%bc%8e`, `%ef%bc%8f`) and a
server's own rewriting remain. That residual stays the operator's, as the Gateway's redirect
policy already is. A server that folds path case causes a false refusal, not an escape.

**What changes for a reader.** Both repository readers implement the two refusals, splitting
a segment at the first of its delimiters. Reader controls on altered copies of a staged research
vector hold each refused spelling as a scope entry (`input-malformed`) and as a receipt's
endpoint (`acquisition-invalid`), every escaped delimiter among them, and a `;` on an ordinary
segment still admitted; segments with two delimiters hold the first one. The cross-reader test
compares their reports. No staged vector changes. None of the six endpoint-scope vectors
carries an escaped slash, backslash or delimiter, or a `;`, in any URL, and every vector's
answer stays the same. The reference Runner's matcher
and the Desk's admission check
([desk pull request 445](https://github.com/Judgment-Pack/judgment-pack-desk/pull/445),
[desk issue 456](https://github.com/Judgment-Pack/judgment-pack-desk/issues/456)) follow as
their own pull requests.
Its review is round 16 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-16.md` with the maintainer's disposition of each finding (two MEDIUM and five LOW,
all applied). The review was same-vendor, at the maintainer's direction while the OpenAI
reviewer was unavailable.

## Summary

A **dialect** is a pack's terms spoken in a system's: the declared, reusable translation between a
system and a pack. Its input side says how the facts and the evidence availability a pack's
evaluation takes are obtained — from sources, each a declared acquisition of one kind, pinned so
that a reader can hold the bytes it produced by their digest — and how they are derived from those
bytes: case and source parameters, copies and derivation rules, calculated values with their
lineage, and the classes each target admits. Its optional output side says how a disposition
becomes the arguments of a write, as the gateway's decision policy does. Applying the input side at
one instant to a case and to concrete acquisitions produces a **preparation**: what each target was
derived from, under which receipt, at which instant, in a canonical form whose SHA-256 is the digest
the Runner passes the runtime and the runtime records as the evaluation record's binding.

This RFC proposes the dialect as a companion document of the specification, with one reader
conformance class, the *preparation verifier*, which recomputes a preparation from the dialect, the
case, the acquisitions and the input profiles it trusts, and holds a record's binding to it.
Version 2 of the dialect document is the Runner's mapping v2, byte for byte, and the preparation's
canonical form is the Runner's, stated here. Version 3, which the reference Runner reads, adds an
unbound form of an `operation`, bound at import, and four source kinds more — `http`, `sql`, `web`
and `research` — defined and not claimable: the reference Runner prepares `research`, whose
twenty-six vectors are staged, and nothing implements the other three. The research-contract
amendment adds typed research fields, generated AI and web bindings,
and declared reconciliation over earlier research results; no preparation or vector is claimed.
The output side is defined by reference to the gateway's decision policy, its vectors deferred to
a later RFC.

What a preparation establishes is stated per part. A derivation is recomputable, and a verifier
that recomputes it establishes it itself. An acquisition's bytes are not: they are held by their
digest, and what they establish is the gateway receipt's business, byte lineage and not truth. A
research record establishes the least of all. The Runner's forty-seven vectors are staged byte for
byte. Two readers, each written from the text, the second without sight of the first, recompute
every preparation that can be recomputed, forty-one, byte for byte, with the extensions since
the first nine and the skipped-source correction made to both, and give every vector the same
answer, and their reports agree with the Runner's on the surface they share, the verification of a
preparation; the one check they
leave out, of an export's retained result against its record, is the export's, not a preparation's.

## Problem

Core §8.2 takes one facts document and one evidence-availability document, and "defines no fact
namespace, merging, or acquisition". That boundary is right for Core, and nothing here moves it. But
a record now commits to how those documents were made. The reference runtime records a caller's
binding on the evaluation record, as given and never interpreted (runtime ADR-0050), and for a run
the Runner prepared, that binding is the SHA-256 of the Runner's preparation in the Runner's
canonical form. Today only the Runner's own verifier, `verify-run`, can read a preparation and hold a
record's binding to it. A third party that holds a record, its receipts and a preparation — the
counterparty, an auditor — cannot check the binding without the Runner's code and the Runner's words,
which describe one implementation, move with its releases, and sit beside its service, its exports
and its journal.

Two more parties need the format to be nobody's code. The Desk's inputs — import recipes, selected
records, and the research line's recipes and research records (Desk #369, #371) — produce mappings
and hand them to the Runner, and each new kind of input is today a change to the Runner with no
stated format. And the Judgment Exchange (#142) is to hold dialects as published entries, each
verified by running it on its fixtures: an entry whose input side is one program's convention can be
verified by no one else.

The [RFC index](README.md) states the rule this record applies: "A format that independent tools must
agree on is a candidate for the specification. An algorithm or engine belongs to a runtime. A hosted
service belongs to a product." The dialect and its preparation are the first kind. The Runner's
service — its jobs, exports and journal — and the gateway's acquisition are the others, and are
cited here, not taken up.

The checkpoint witness statement was in the same situation while it lived only in the gateway's
`SPEC.md`, and [RFC 0017](0017-checkpoint-witness-statement.md) resolved it by taking the format up as
a companion document, with the gateway's vectors byte for byte. The same move applies here.

## Evidence

- **The format, in use.** The Runner's mapping v2 is "implemented in Runner and Desk's advanced Jobs
  mapping workflow" (`MAPPING-V2.md`): typed case and source parameters; `operation` sources pinned
  by an installation's input profile and its digest, with a maximum age; copies and the vendored
  derivation rule; calculated values (the Runner's issue #14); admission by class. The Runner passes
  the preparation's binding to the runtime on every operational evaluation since its `v0.9.0`, and
  the runtime records it since its `v0.31.0` (ADR-0050).
- **The vectors.** Forty-seven, generated by the Runner from fixtures its tests write with a real
  runtime, and frozen: the Runner calls them "hand-maintained normative data". Two of the Runner's
  tests hold it to them, byte for byte, and run `verify-run` on each. They are a calculated run,
  signed, witnessed and bound; the same recomputed a second later; a record from before the binding;
  a binding of another scheme; altered lineage; a retained result that differs from its record; two
  sources whose rules read parameters no receipt commits; a case-only run with the characters the
  canonical form escapes; the case parameters `-0`, 2⁵³−1 and −(2⁵³−1), kept as written; and, added
  since, one source of shape `http` (`http-shaped-source`), and the first two of dialect version 3:
  the calculated run's dialect written as version 3 (`version-3-bound`), and a dialect published
  unbound and bound at import with its binding document (`unbound-bound-at-import`); and, added
  with the amendment that staged them, twenty-six research vectors, the runs of §11's two
  examples, among them two whose inputs were changed after the run, their recorded preparation held
  fixed (`retained: "recorded"`); and the thirty-ninth,
  `skipped-source-dependency-unavailable`, whose skipped outcome and entries keep the Runner's form;
  and the fortieth and forty-first, `acquired-dependent-source` and
  `acquired-dependent-source-unknown`, whose acquired dependent source, its claim `resolved` or
  `unknown`, names every declared source parameter in `dependencies`; and the six
  `endpoint-scope-` vectors, whose research source reads its pages through a page profile that
  carries an endpoint scope in place of one endpoint (Runner pull request 142).
- **Two readers, from the text.** Two preparation verifiers in this repository are written from the
  companion document's text, and they agree on all forty-seven staged vectors byte for byte: each
  recomputes every preparation that can be recomputed equal to its `preparation.json`, with the
  digest its `preparation.sha256` states, and gives every vector the answer the staged manifest
  records; their reports are equal on every vector. On the tenth, on the eleventh and twelfth,
  `version-3-bound` and `unbound-bound-at-import`, on the twenty-six research vectors and on the
  thirty-ninth to forty-seventh, that agreement adds no independence: each change was made to both
  readers by an author who had read both (Implementation). The first reader's reports agree,
  wherever the class reports them, with `verify-run`'s on `targetsByClass`, `unsignedParameters`
  and `unsignedFreshness`, and with the export on the facts and evidence-availability documents.
  - The first, `tools/dialect_verify.py` (commit `f821757`, corrected at `3c9520a`), was written by
    the text's author, with the vectors in view, from the companion document, the two sections of the
    checkpoint witness statement it adopts and RFC 8032; its author did not read the Runner's code. It
    uses Python's standard library alone, Ed25519 included.
  - The second, `tools/dialect-verify-ts/` (commit `e2d41c5`), was written by a different author, in
    another language, TypeScript, from the companion document's text alone, under a protocol that
    forbade sight of the first reader, its test, the reference Runner's words and this RFC's Evidence
    and Implementation sections. It read the vectors as data and this repository's manifest of their
    answers; its README and pull request #145 list what it read. It uses Node's built-ins alone, and
    computes Ed25519's equation itself.
  - The reference Runner's `verify-run` is a third reader of the same bytes, in its own repository.
- **The output side.** The gateway's decision policy holds a write to its decision record: `bind`
  (gateway ADR-0011), `fix` and `closed` (gateway ADR-0016, gateway #258, released in `v0.14.0`), and
  `requireSignedRecord` (gateway ADR-0012), its digest carried by every action receipt it governs.
- **The research line.** Desk #369 and #371 specify an ICP research recipe — a prompt and reviewed
  constraints, an AI connection and model by name, candidates with field-level supporting evidence,
  a run record — and its handoff into pack and graph evaluation through mapping v2's generated-input
  admission. Neither is built as a writer of this format yet; the `research` kind is the form they
  would write.

**The standing of that evidence.** Both readers are this project's, and both authors are AI coding
agents of one model, Anthropic's `claude-opus-5-5`, each working from a brief of its own. The first
reader's author is the text's: it drafted the companion document from the Runner's documentation,
the derivation rule's specification, the gateway's `SPEC.md` and the vectors, examined as files and
with small scripts of its own that took their digests and checked their signatures, and then wrote
the reader from the companion document alone, those scripts set aside. The second reader's author is
another session, which did not draft the text and saw neither the first reader nor the Runner's
words. A cross-vendor review that was allowed to read both readers, by OpenAI's `gpt-5.6-sol`, found
no sign that the first reader was in view, and one affirmative sign that it was not: the readers
disagreed on one case no vector holds, a `freshWithin` naming a declared parameter of the wrong type,
which the text decided in the second reader's favour and to which the first reader was corrected in
pull request #147. That round's record and the maintainer's disposition of each finding are on pull
request #145, and the correction's note on #147.

**What that establishes, and what it does not.** For [RFC 0000](0000-rfc-process.md)'s evidence bar,
it establishes that two implementations agree on the vectors, the second written from the text
without sight of the first. The second's independence rests on the recorded protocol — its author's
account of what it read, and what a reviewer could check from the code — and not on separate
organisations: both readers are one project's, by agents of one model, under one maintainer. Nor
does it show that the two interoperate where the vectors are silent: there each reader's tests are
its own. The reference Runner's `verify-run` is a third reader of the same bytes, in its own
repository and of the same project. What the bar still asks is Unresolved question 9.

**What writing the readers found.** Writing the first found three things the text did not say, each
fixed in the text and not in the reader: whether a copy may name one evidence requirement twice (it
may not); where a source parameter's `parameter-invalid` falls among a source's findings (first); and
where a failure of the case's own read falls (after the case's parameters, before every source). And
eight rules that neither the Runner's documentation nor its vectors decide, on which the text takes a
position and says so (Unresolved question 1). Writing the second found six points on which the text
had left the readers a choice, which its README records, set apart by the cross-vendor round from the
rules the text states or incorporates by reference. On those six the text, not the readers, now
decides, as the maintainer decided them: the report's form and the exit statuses (§11);
the byte-bound scans and the nesting convention (§12); the extraction of a version-2 record (§11);
"but for case", ASCII case only (§11); a `freshWithin` naming a declared parameter of another type,
which is false (§6.3); and a requirement id, a non-empty string of no other form (§6.3). Each of
those sentences has a test in each reader, and where a reader did not follow one it was changed to
it in the amendment that wrote them; that amendment's author read both readers, so those changes are
the text's, and add nothing to the second reader's independence. Beside them are the readings both
readers take where the text names a member without a form, held by no vector: `http`'s `path` as a
string template; `http`'s `headers` as an array of non-empty strings; and a `sql` binding's `name`
and `type` as non-empty strings (the amendment of 2026-10-15 that read version 3, which read
`research`'s `evidence` so too, the form the research-contract amendment then gave it). Both
readers read the research contract since pull request #181 for issue #176, one author's extension
of both from the text, held to each other on hand-written documents and, until the amendment of
2026-10-16, to no vector. Where that
text leaves a choice they take one reading each: a plain read's `unwrap` pointers and a copy's
`source` are held to the closed list as froms, never under `values`; no pointer descends below an
observation's `value`; a decimal's 128 is counted in characters; a research
source's question commits a parameter only under the record's own receipt; an acquired record
with no receipt at all is still listed in `unsignedFreshness`, its `receipts` empty; and a field
declared twice is `input-malformed` once forms are checked, but before that phase 3 measures its
answers by the first declaration of the name whose `type` is one of the six.

Round 9, issue #182 item 2, makes the reconciliation condition list the rule (§6.4), including
descendants of `/value` and `/values` and the restrictions on listed sources and declared fields,
so it is no longer a reading left to the readers; neither reader's answer changes. Item 3 removes
a response case the acquisitions cannot carry; neither reader implements that case. Amendment
decisions 3 and 4 require no reader change. Issue #182 item 4 settled a disagreement no vector
holds, also present on operation receipts: a non-string `servedAt` or `observedAt` gave
`acquisition-invalid` in the first reader and `acquisition-stale` in the second; a malformed
`callIndex` or `sessionId` gave `acquisition-invalid` in the first and `acquisition-sessions` in
the second; and both gave `acquisition-stale` for a string with no instant. The pull request for
issue #185 corrected both readers to the text, by one author who had read both: all three cases
are `acquisition-invalid` in each, before the time and session rules, in versions 2 and 3, on
operation receipts, every retained research response and the record's own receipt, and a
`sessionId` is otherwise any string. The TypeScript README now gives §6.4's closed condition list
in place of the removed "Pointers are …" sentence. Each reader has a unit case for each answer,
and the cross-reader test gives both readers the same cases, their reports equal byte for byte;
the twelve vectors' answers do not change. That correction adds nothing to the second reader's
independence, and supplies no vector.

Round 15 adds `endpointScope` to both readers, by one author who read both. Altered copies of
a staged research vector hold the new profile form, scope matching, bounds and digest changes;
the cross-reader test compares their reports. These are repository reader controls, not
Runner vectors, and add no independent implementation evidence. The Runner's acquisition and
replay evidence required by issue #199 was a follow-up; its six vectors are staged since
(Conformance).

Round 16 adds to both readers the refusal of an escaped slash or backslash, and of a dot segment
before a segment's first `;` or escaped delimiter, in the constrained page form, by one author
who read both. Altered
copies of the same staged research vector hold each refused spelling as a scope entry and as a
receipt's endpoint; the cross-reader test compares their reports. These are reader controls,
not Runner vectors, and add no independent implementation evidence. No staged vector carries
these spellings, and no vector's answer changes.

One vector is answered otherwise than `verify-run` answers it, by design:
`disposition-differs-from-audit` alters the Runner's export, not the preparation or the record
(Conformance).

## Amendment of 2026-10-22: data quality and typed research results

The maintainer accepted issues #170 and #169 as proposed. This amendment makes deterministic
conversion, multi-observation reconciliation and presence/type/domain quality findings part of a
target's declared read, with every rule in the dialect digest and every application in preparation
lineage. The closed conversion set is intentionally not a scripting surface; failures yield no
coerced fact. `precedence`, `agree` and `first-present` are the only reconciliation modes, and
last-writer-wins remains forbidden by the target-ownership rule.

The amendment also gives `research` the `results` typed-contract spelling and explicit observation
states, portable versioned acquisition-source profiles, and required execution evidence containing
the resolved model/profile/settings and retained response bytes. Installation bindings continue to
own credentials, local connection ids, retries, concurrency, allowances and approvals. Replay
validates the retained bytes and applies the ordinary reads and targets without calling a model or
the web. These declarations affect the dialect digest; installation binding does not.

The two repository readers and the hand-written staged quality vectors implement these forms. This
does not implement the Runner work tracked by Runner #86, nor the gateway acquisition capabilities
tracked by Gateway #275. It changes no Core qualification policy: an omitted quality target reaches
the pack as unknown and the pack's `onUnknown` decides the consequence.

## Amendment of 2026-11-12: dialect format 4.0.0

This amendment answers
[issue #316](https://github.com/Judgment-Pack/judgment-pack-spec/issues/316). It was proposed as a
draft, and the maintainer adopted it for `specVersion` `0.6.0` on 2026-11-16 (the amendment of that
date). Its review is round 17 of this RFC, recorded under
[`rfcs/reviews/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/rfcs/reviews) as
`0018-round-17.md` with the disposition of each finding (three MEDIUM and five LOW, all applied): a
clean-room review, same vendor, not a cross-vendor claim. The Specification and companion are
amended equally: §2.2 is new, and §§2.1, 3, 6, 6.3, 9, 11, 12, 13 and 14 point to it.
Core is unchanged: `specVersion` stays `0.5.0`, and the pack grammar is untouched.

**The problem.** In dialect versions 2 and 3, a derivation rule exists only on a source's read, so
a caller that already holds the case cannot derive facts from it without a source; parameters are
scalars, so a rule cannot test membership in a supplied list; a rule compares a field with a
parameter for equality only, and `freshWithin` looks backwards only; a claim copies values and
cannot state a literal; and a duration, a distance or a speed can come only from a calculator,
which is a call.

**The decisions proposed.** Each is the narrowest form the issue's ask admits.

1. **A named format, `4.0.0`, with no integer twin** (§2.2). It follows RFC 0021: `formatVersion`,
   `id` and `version` REQUIRED, and no integer `version` `4` defined. It is format `3.0.0`'s family,
   every rule of §2.1 holding, its one-way encoding among them, with additions. *Why:* the named
   formats are where new forms go; an integer twin would be a second spelling of one format.
2. **A rule on the case** (§2.2.1). `case.rule`, optional, of rule version `2.0.0` alone, reads the
   case document in the case's scope. The copy's `facts` and `evidence` stay REQUIRED; the case's
   read becomes `{"copy", "rule"}` under one read digest; the rule's targets have the case's class,
   `asserted`, and §8.1 holds the copy and the rule together, a requirement included. *Why:* the case
   stays one source, of the operator's say, so its class cannot change by moving a derivation into
   it; keeping the copy REQUIRED means a case of `3.0.0` changes nothing but its selector.
3. **Three parameter types** (§2.2.2, §2.2.3): `decimal`, Core §2.2's grammar; `string-list`; and
   `address-range-list`, IPv4 and IPv6 ranges in a closed text form, bits after the prefix zero, the
   two families never meeting. A list MAY be empty and MAY repeat an element. *Why:* membership needs
   a list, and an ordered comparison against a parameter needs Core's decimal; a closed form read
   without a platform's address parser keeps two readers alike; refusing `192.0.2.1/24` refuses an
   ambiguity, a host or a network, instead of resolving it; a repeated element changes no answer.
4. **Rule version `2.0.0`** (§2.2.4), three-part as the issue asks, `"1"` unchanged. In format
   `4.0.0` it is admitted on the case and on a source's read; a `research` read and §6.4's
   reconciliation keep `"1"`. It adds `aheadWithin`, `freshWithin` forward; `compareParam`, an
   ordered comparison against a parameter; `inParam`, membership by code point or by range; leaves
   over a derived value; and claim facts with a literal `value` or a `derived` value beside `from`.
   A leaf that names a parameter of a type its member does not take is refused. *Why:* version 1's
   `freshWithin` of another type is false because a ported rule fixed it so (§6.3); a new version
   need not keep that, and a refusal shows an author's mistake at the dialect, not as a quiet false.
   Ordered comparison is Core §7.4's, exact and by mathematical value, widened to §1's integers,
   which this document reads exactly; a number that is not an integer stays outside, as Core keeps
   every number outside.
5. **Built-in derived values** (§2.2.5): `duration` in signed seconds; `distance` in whole
   millimetres on a sphere of radius 6371008800 mm, by a stated fixed-point algorithm at scale
   `10^30`, rounded down; `speed` in millimetres per second, rounded down, none at a zero duration;
   at most 16 to a rule, each computed before the first clause, each an integer or none. *Why:*
   integers in the smallest unit keep every value in §1's integers and the `canon` domain, so a claim
   carries one and a preparation commits it; a stated algorithm makes every reader's integer the
   same, where two careful floating-point readers can differ across a millimetre; none, rather than a
   refusal, leaves a rule to decide what a missing or impossible input means.
6. **The preparation** (§2.2.6): `formatVersion` `"4.0.0"` in place of `version`, since the format
   has no integer; the case outcome's `rule`; the case's lineage, its copy's entries then its rule's;
   `derivation` on each entry of a target of a rule of version `2.0.0`; and the case's
   `unsignedParameters` entry before every source's. `verification` and the binding's `kind` are
   unchanged. A target the match did not write carries `{"by": "none"}`, and so does every target
   of a read that was not applied, a skipped source's or one whose calculator did not compute; a
   pointer two entries of the match write takes the later entry's value and `derivation`. *Why:*
   the issue asks the preparation to commit the parameter values used; §9.2's `parameters` already
   carries every scope value, each list element included, under the digest, so no new member is
   needed for it. `derivation` says which of four ways wrote a target, so a reader of the
   preparation alone can tell a copied value from a literal and from arithmetic.
7. **Bounds, and the readers that do not read the format** (§2.2.7). The literal and the list
   element take Core §4.1's text-value and text-list-item rows; the number of derived values and of
   a list's elements have no row, and their maxima hold under every profile until Core gives them
   one. The `decimal` type's 128 characters are part of the type, under every profile: they decide
   whether a value is comparable or a coordinate, so a profile that raised them would change
   answers, not only refusals, and Core §4.1 changes no domain. A reader of the text before this
   amendment takes §11's phases 0 to 3 as for any document and refuses a document of the format that
   passes them in phase 5, as an unknown selector, `input-malformed`, as the preserved `v0.3.0`
   reader does; one of this text that does not read the format counts it as `3.0.0` and refuses it
   `version-unread` in phase 4, so that every reader of this text that refuses the format refuses it
   with one answer.

**Compatibility.** No answer to a document of format `2`, `3`, `2.0.0` or `3.0.0` changes: each form
this amendment adds is refused in them, `input-malformed`, as before. No digest, preparation or
vector of them changes, and the forty-seven staged vectors and the counts the companion gives stay
as they are. Outside this amendment, the workflow schemas name a dialect's `formatVersion` as
`2.0.0` or `3.0.0`, and the dialect-recording preparation schema requires an integer `version`, so
neither admits the format yet (open question 2).

**Conformance.** The vectors are hand-written and staged under `conformance/dialect/format-4/`:
two end-to-end dialects, one with a case rule and no source, and one of three sources whose reads
are rules of version `2.0.0`, the third skipped, whose manifest pins each file by its SHA-256 and
gives the report of a reader of the format and of one that does not read it; and 167 rows, one for
each form and refusal. Their distances come from `tools/dialect_builtins_reference.py`, which
computes the sphere's distance by another formula. The bounds one over each maximum are reader
tests, and so are a source parameter's bounds and a calculator that did not compute, on copies of
the second vector signed again under its key, RFC 8032's published test seed, and the preserved
`v0.3.0` reader's refusal of both dialects.
None is in the manifest of the forty-seven, in a corpus or in a claim. The Python reader reads the
format; the TypeScript reader refuses it `version-unread`, which a test holds. No preparer writes it.

**Open questions.**

1. **A second reader.** The issue asks for the second reader's agreement before any claim. The
   TypeScript reader does not read the format; until it does, one reader's answers are the vectors'.
2. **The schemas outside this amendment.** `schema/workflow-1*.schema.json` enumerates a dialect's
   `formatVersion` as `2.0.0` and `3.0.0`, and `schema/dialect-recording/1/preparation.schema.json`
   requires an integer `version`. A workflow stage that names a dialect of format `4.0.0` is not
   admitted in `0.5.x`: RFC 0020 §3 refuses its selector `version-unread`, and
   `schema/workflow-1.schema.json` is in the `0.5.0` normative record, which every `0.5.x` release
   carries byte for byte. Its admission cannot come before `specVersion` `0.6.0`, and it needs the
   format's acceptance and a release-digest encoding of a dialect of format `4.0.0`, which is
   RFC 0020's to define and is not decided: RFC 0020 §1 names the
   release digest by the reference Runner's encoding at a commit, and that encoding has no form of
   the format. No recording holds a preparation of the format until the recording schema changes in
   its own document. The amendment of 2026-11-13 gives this question's text. The amendments of
   2026-11-15, this RFC's and RFC 0020's, propose an answer for `0.6.0` (issue #326).
3. **Units and model.** Millimetres and millimetres per second, rounded down, and the sphere of
   radius 6371008800 mm. Whether an ellipsoidal distance or another unit is wanted is open.
4. **The accuracy statement** is a measurement over the inputs tried, not a bound shown for every
   input (§2.2.5). The difference is largest near an antipode: 7.7·10⁻⁶ mm at the largest found,
   against 5·10⁻¹⁸ mm over pairs far from one. Whether a bound shown by analysis should replace the
   measurement is open.
5. **Speed's edges.** Speed is none at a zero duration and takes the duration's magnitude, so the
   order of the two instants does not change it. Whether a negative duration should give none is open.
6. **Where version `2.0.0` applies.** On the case and on sources, not on a `research` read or
   §6.4's reconciliation, whose rules stay version `"1"`.
7. **The case's `unsignedParameters` entry**, first, with the kinds `case` and `runAt` alone, and
   naming a derived value's parameter whether or not a clause reads the value.
8. **IPv4-mapped addresses.** `::ffff:192.0.2.1` is IPv6, in no IPv4 range. Whether to map it is open.
9. **The new maxima's rows.** 16 derived values and 1024 list elements have no Core §4.1 row, so
   their extended values wait for one; the literal and the element bytes reuse rows written for
   research values. The `decimal` type's 128 characters are a domain, not a maximum, and no profile
   raises them.
10. **A literal operand.** `compareParam` and `inParam` read a parameter only, as the issue asks;
    whether a rule may compare against a literal is open.
11. **Lists as sets.** A list may repeat an element and may be empty; whether a list should be held
    distinct is open.
12. **Numbers that are not integers** are not comparable: a field holding the number `1.5` makes
    `compareParam` false whatever its relation, and only the string `"1.5"`, of type `decimal`,
    compares. Whether `compareParam` should read a number's literal, as Core does not, is open.
13. **Lists in requests.** A `$param` and a calculator's input may carry a list or a `decimal`; a
    `$text` and an `adapter-http` query template may not. Whether a request should carry a list is
    open.
14. **Membership's equality** is by code point, with no folding or normalization; whether a list
    should declare a fold is open.
15. **The review.** Round 17, a clean-room review of this amendment and its reader (same vendor, not
    a cross-vendor claim), found no HIGH; its three MEDIUM and five LOW findings are applied
    (`rfcs/reviews/0018-round-17.md`). No review by another vendor has run.
16. **A preparer.** The reference Runner does not read or write the format, and no recording of it
    exists.

## Amendment of 2026-11-13: format 4.0.0's bounds stated once

This amendment answers part of
[issue #324](https://github.com/Judgment-Pack/judgment-pack-spec/issues/324). It changes the
format `4.0.0` of the amendment of 2026-11-12 and no accepted text, and was adopted with it for
`specVersion` `0.6.0` (the amendment of 2026-11-16). The Specification and companion are amended equally, in §§2.2.2, 2.2.4 and 2.2.7. Core
is unchanged, and so is every file of the `0.5.0` normative record.

**The problem.** §2.2.4 gave a literal's bound as 8192 UTF-8 bytes, with no profile, where §2.2.7
gave the bound under each profile, so the text stated one bound two ways. And §2.2.2 said the
`decimal` type's 128 characters do not change with the profile, without naming Core §4.1's row
"Dialect decimal string characters", 128 under `base` and 256 under `extended`, which a reader can
take for the type's length.

**The decisions.**

1. **§2.2.7 states the format's bounds, and §§2.2.2 and 2.2.4 point to it.** A literal is at most
   Core §4.1's "Dialect text value bytes" and a list element at most its "Dialect text-list item
   bytes", each under the document's profile; the bundled verifiers support `base` alone and refuse
   a document of the format that declares `extended`, `profile-unsupported`, before they measure
   any of these. *Why:* a number written in two places can come to differ, and the rule by profile
   was already §2.2.7's.
2. **§2.2.2 names the row the `decimal` type does not take.** Core §4.1's "Dialect decimal string
   characters" is the ceiling of a research decimal string (§12), which `extended` raises; the
   type's 128 characters are a domain and stay the same under every profile, as decision 7 of the
   amendment of 2026-11-12 gives. *Why:* the same number under a similar name invites the reading
   that `extended` widens the type, which would change answers, not only refusals.
3. **One table in the Python reader.** The reader takes the literal's and the list element's bounds,
   and §12's research text value and text-list item bounds, from one table of Core §4.1's `base`
   rows, and a test holds that table equal to Core's. *Why:* two constants for one row can drift.

**Compatibility.** No answer changes. Under `base` every bound keeps its value, and a document of
the format that declares `extended` was refused `profile-unsupported` before this amendment and
still is. No digest, preparation or vector of any format changes.

**Conformance.** Four rows join the format's staged rows, now 171: a literal of 8192 UTF-8 bytes and
one of 8193, and a list element of 1024 bytes and one of 1025, each written in two-byte characters,
so that a reader that counts characters instead of bytes answers the longer one wrongly. A reader
test holds both readers' refusal of a document of the format that declares `extended`. None of the
rows is in a corpus or a claim.

**What this amendment leaves open.** A workflow stage that names a dialect of the format, and a
recording of its preparation, are open question 2 of the amendment of 2026-11-12, whose text this
amendment replaces.

## Amendment of 2026-11-15: recordings of formats 4.0.0 and 4.1.0

This amendment answers
[issue #326](https://github.com/Judgment-Pack/judgment-pack-spec/issues/326) (milestone `v0.6.0`),
and the maintainer adopted it for `specVersion` `0.6.0` on 2026-11-16 (the amendment of that date).
It answers that issue's second and third decisions; [RFC 0020](0020-workflow.md)'s amendment
proposal of the same date answers the first, the release digest of a stage of either format. Each
decision is taken at the recommended answer unless the maintainer answers otherwise on #326. It is
staged for `specVersion` `0.6.0`. The Specification and companion are unchanged, and so is every
file of the `0.5.0` normative record and `schema/dialect-recording/1/`. Formats `4.0.0` and `4.1.0`
([RFC 0033](0033-paged-operation-source.md)) stay proposed.

**The problem.** `schema/dialect-recording/1/preparation.schema.json` requires an integer `version`,
`2` or `3`. A preparation of format `4.0.0` has `formatVersion` in its place, the case outcome's
`rule` and each entry's `derivation` (§2.2.6); one of format `4.1.0` has besides an acquired paged
source's outcome `paging` and its entries' `receipts` with no `receipt` (RFC 0033 section 8). No
recording schema describes either, so no recording of a run prepared through one has a form.

**Decision 2, a recording schema for the two formats.** The options:

1. A version 2 of the family, `schema/dialect-recording/2/`, for preparations of formats `4.0.0` and
   `4.1.0` alone, beside version 1 unchanged (recommended).
2. Version 1 widened in place to a choice between its integer `version` and `formatVersion`.
3. One version for each format: `4.0.0` now, and another for `4.1.0`.

*Recommended: option 1.* `preparation.schema.json` of version 2 is version 1's, with these
changes: `formatVersion`, `"4.0.0"` or `"4.1.0"`, in place of `version`; `rule` on the case's
outcome alone, exactly `{claim, status, reason}`; `derivation` on a lineage entry, one of §2.2.6's
four closed forms; and, in format `4.1.0` alone, `paging` on a source's outcome, exactly
`{end, pages, references}`, never on the case's. `receipts` is admitted on an entry as version 1
admits it in version 3. `export.schema.json` of version 2 is version 1's carrying that preparation,
and changes nothing else, its evaluator versions included (decision 3). The orders the prose gives,
of `cites` among them, stay outside a schema, as in version 1. *Why:* version 1 is published at its
`$id` and the record-shape catalog pins its digest, so widening it in place would change what a
published identifier admits; a format is a selector a reader reads before anything else (§2.1), so
one version for the family of `4.0.0`, with `4.1.0`'s additions held to its selector, keeps each
format's forms apart without a third version within one release.

**`unsignedParameters` is the reading's.** §2.2.6 lists the case's `unsignedParameters` entry among
the ways a preparation of format `4.0.0` differs, but `unsignedParameters` is a member of the
verifier's reading (§11), recomputed and never written into the preparation. Version 2 has no
member for it: the reader recomputes the case's entry, and each staged vector's manifest gives it.

**Which reader checks it.** The schema is informative and no reader validates a preparation
against it: both recompute the preparation and compare its digest (§11). The Python reader
(`tools/dialect_verify.py`) reads both formats and is the reader version 2 is held to: every
reading of the staged vectors of both formats validates against it, and every staged preparation
it refuses is one the Python reader does not read as given. The TypeScript reader
(`tools/dialect-verify-ts`) reads neither format and refuses every document of either
`version-unread`, by name, before any preparation is read, as its test holds.

**Decision 3, version 1's form and `0.5.0` recordings.** The options for version 2 and version 1's
form:

1. Version 2 does not read version 1's form: a preparation of version 2 or 3, and an export
   carrying one, are version 1's, read by version 1's schema as published (recommended).
2. Version 2 reads both forms, and version 1 is retired.

*Recommended: option 1.* *Why:* the two forms are told apart by their selector alone (§2.1), so
each version reads exactly one and neither changes what the other admits; retiring version 1 would
move every published recording to a new identifier for no new form.

Whether a bundled reader reads `0.5.0` recordings first: *recommended, not first.* A recording's
Core version is the export's evaluator version, which bears on every dialect format alike: both
bundled readers, and both versions' export schemas, read `0.2.0-draft` and `0.3.0` alone (Status,
"Recorded evaluator versions"). Reading `0.5.0` changes that paragraph of the published companion
and both readers' tables, and needs a Runner recording under Core `0.5.0` as its vector, of which
none is published. It is a follow-up of its own, not filed by this amendment. Until it lands, a
recording of a preparation of either format under Core `0.5.0` validates against version 2's
preparation schema and not against its export schema, and no bundled reader reads it, as for a
`0.5.0` recording of format `3.0.0`.

**Conformance.** Every reading among the staged vectors of `format-4/` and `format-4.1/` validates
against version 2's preparation schema and none against version 1's; none of the 190 staged
preparations of version 1's form validates against version 2's, nor any of the 93 staged recordings
against version 2's export schema. The staged vectors of `conformance/dialect/recording-2/` hold
both readings' preparations and one refusal for each rule version 2 adds, each a reading's
preparation changed in that rule alone, and the Python reader answers `preparation-differs` for each
refusal. None is in a corpus or a claim. No release carries version 2, and the site does not serve
it, until `0.6.0` is released.

**What this amendment leaves open.** Reading `0.5.0` recordings, as above. A preparer: the reference
Runner writes neither format, and no recording of either exists.

## Amendment of 2026-11-16: formats 4.0.0 and 4.1.0 adopted for 0.6.0

The maintainer adopted the amendments of 2026-11-12, 2026-11-13 and 2026-11-15 for `specVersion`
`0.6.0`, on issues [#326](https://github.com/Judgment-Pack/judgment-pack-spec/issues/326) and
[#328](https://github.com/Judgment-Pack/judgment-pack-spec/issues/328), and accepted
[RFC 0033](0033-paged-operation-source.md), whose format `4.1.0` lands here. The reviews are those
recorded on pull requests 329, 330, 331 and 332, by a model of the drafting vendor: same-vendor reviews,
not a cross-vendor claim. The maintainer waived the review by another vendor for this work.

**What changes.** The Specification and companion are amended equally. §2.2 states format `4.0.0`
without "proposed", and the Status says so. RFC 0033's sections 1 to 11 land as §2.3, its section
references read as §2.3's and its options for a `prevSignature` at odds with its receipt's call
index decided as recommended, check 1's; section 9's entry lands in §13; and the sentences its
section 12 lists are amended in §§2.1, 5.2, 9.1, 9.2, 9.3, 11, 12, 13 and 14, each naming §2.3 for
"the paged source's rule". `schema/dialect-recording/2/` is released with `0.6.0`, informative.
Core `0.6.0`'s rules are `0.5.0`'s; only its selector moves.

**What does not change.** No document, digest, preparation or vector of format `2`, `3`, `2.0.0`,
`3.0.0` or `4.0.0` changes its answer. The vectors of `format-4/`, `format-4.1/` and `recording-2/`
stay hand-written, in no corpus, and no claim names either format (§14). The TypeScript reader still
refuses both formats `version-unread`. The reference Runner prepares paged sources since its pull
request 299 (`v0.34.0`); this repository runs none of the Runner's tests, and no Runner recording
of either format is among the vectors. Reading `0.5.0` and `0.6.0` recordings stays a follow-up
(the amendment of 2026-11-15).

## Amendment of 2026-11-16: the `terraform-file` source kind (proposed)

This amendment places the text of [RFC 0038](0038-terraform-file-source.md), accepted on
2026-11-16, in the dialect's source kinds. It changes no accepted text. The Specification and
companion are amended equally: a row of §4's table of kinds and a new §4.5. Core is unchanged, and
so is every file of the `0.6.0` normative record.

**The decision.** The kind is proposed. RFC 0038 defines its members, its reading in seven steps
with their refusals, the accepted Terraform output formats, its selection and its acquisition
record; §4.5 restates them. Whether the kind joins version 3 or opens the next version is RFC 0038's
Unresolved question 1, and stays open. *Why:* the dialect's source kinds are defined in §4, and a
second text of the kind elsewhere could come to differ.

**What this amendment leaves open.** The version that admits the kind; how a refusal of §4.5's
steps maps to a source outcome (§9.2), which RFC 0038 does not state; a reader, and vectors. Until
a version admits it, the kind is defined and not claimable (§4).

## Amendment of 2026-11-17: the `terraform-file` kind's readings

This amendment settles readings of §4.5 that RFC 0038 left open, before any specification version
carries the kind. The Specification and companion are amended equally, in §4.5 only; Core is
unchanged, and so is every file of the `0.6.0` normative record. Each reading but the last is what
the reference runtime's reader does (`v0.48.0`); the last, deposed objects, is a choice the reader
does not yet follow. §4.5 gains a list of the vectors each reading needs beside RFC 0038's.

- **A stream's `TF-SIZE`** (issue #353). A file is still read to its end, and its `TF-SIZE` carries
  the whole file's sha256 and size. An input read as a stream, such as standard input, is read to
  at most `maxBytes` and one byte more, and a longer one is `TF-SIZE` with neither member and with
  a fixed reading that the input was a stream. *Why:* a stream that never ends would otherwise
  never be refused; the code stays one, so a caller sees one failure for an input too large,
  wherever it came from, and a digest identifies bytes the caller holds, which a stream's are not.

- **A bound on the acquired value** (issue #346). The value can be longer than the file: normal
  forms expand numbers, and `afterUnknown` pointers repeat member names once per unknown position
  below them. It is held to `L`, the lesser of 268435456 and sixteen times the file's length, and
  past it is `TF-VALUE-LIMIT`, after `TF-SELECT-BOUND` and `TF-NUMBER`: when its canonical form is
  longer than `L`, or when one plan resource's pointers, each charged its length and eight bytes
  more, pass what remains of `L` before that resource. *Why:* every reader then refuses the same
  files, and a reader can refuse before it allocates; the charge of eight bytes is what the
  reference runtime holds for each pointer it keeps, and a reader that charges less would accept
  files the reference reader refuses.

- **A mirror whose shape differs from the value** (issue #347). Terraform writes the mirror in the
  value's shape, and a reader must still read other input. Positions are matched as RFC 6901 tokens
  are: a mirror member over an array names the element its name indexes, a mirror array's element
  `k` over an object names the member `k`, and any other token names nothing; a non-empty mirror
  object or array over a string, number, boolean or null removes that value when it marks any
  position `true`. Step 5 is restated to match: a mirror is any value of `true`, `false`, objects
  and arrays, and one with a string, number or null in it is `TF-SENSITIVITY`. *Why:* the reading
  removes at least as much as any narrower one, and fails closed where no reading of the shapes can
  say what a mark covers.

- **The batch id bound** (issue #351). RFC 0038 §6 gives each batch line the id `<address>`, and
  neither text bounded it, while the reference runtime's batch evaluation refuses an item id over
  256 bytes. §4.5 now says a line's id is 1 to 256 bytes of UTF-8, and a selected resource outside
  that refuses the whole run before any line is written, with the batch tool's code
  `FACTS-ID-LIMIT`, checked over every selected resource before the facts bound. *Why:* a batch the
  tool writes is one that evaluation reads; refusing the run, rather than leaving a line out, keeps
  a gate from passing a plan whose riskiest resource it never judged. The code is the batch tool's,
  not the dialect's, as the batch is a product format.

- **Deposed objects** (issue #348). A deposed object, one an apply replaced but has not yet
  destroyed, shares its resource's address, and RFC 0038 neither carried its deposed key nor said
  how the two are told apart. This is a design choice, not the reference runtime's reading, which
  carries no key. A resource's deposed key (`deposed` in a plan, `deposed_key` in a state) is a
  string when present, and its **id** is its address, or its address, ` deposed ` and the key. Two
  resources of the read section with one id are `TF-DOCUMENT`; the acquired object carries the key
  as `deposed`; the value is sorted by id; and a batch line's id is the resource's id, under the
  256-byte bound. *Why:* the smallest change that keeps every batch id unique and bounded. Dropping
  deposed objects would let a gate pass a plan without judging a destroy; folding the key into
  `address` would change what `select.address` and packs read; ids by position change when the
  file does; refusing every deposed object refuses real output; and a check in the batch alone
  would leave the dialect's value with two objects it cannot order. Terraform writes the current
  object and its deposed ones under one address with distinct keys, so its own output never has
  two resources of one id.

**What this amendment leaves open.** What RFC 0038 and the amendment of 2026-11-16 leave open: the
version that admits the kind, how a refusal maps to a source outcome (§9.2), the first accepted
format table, and the vectors themselves, which are recorded from Terraform and none of which is
written yet. (*The next amendment settles the version and the first table, and has the vectors
written by hand.*)

## Amendment of 2026-11-17: the `terraform-file` kind's version, first table and vectors

This amendment records the maintainer's rulings on RFC 0038's two open questions and on its
vectors, made before any specification version carries the kind. The Specification and companion
are amended equally, in §4's table of kinds, §4.3's opening and §4.5; Core is unchanged, and so is
every file of the `0.6.0` normative record.

- **Version 3** (RFC 0038, Unresolved question 1). The kind joins version 3, which stays proposed,
  and so, by §2.1, the named formats of that family; it is proposed there as §4.3's four kinds are:
  §4's table gives it `3, proposed`, and a document of version 2 that names it is refused, as one
  that names any kind of version 3 is. Neither
  repository reader knows the kind yet: each refuses a source of it as a kind its version does not
  list, `input-malformed`, where the text now holds it to its form and refuses it `kind-unread`; no
  vector decides it. *Why:* joining version 3 is the simpler of the two, and changes a proposal and
  no claim: no claim of §14 is available yet, and none names format `4.0.0` or `4.1.0`.

- **The first format table** (RFC 0038, Unresolved question 2). Plan `1.0`, `1.1` and `1.2`, and
  state `1.0`: the table the reference runtime's reader holds as `proposed-1`. The table's release
  number, which the acquisition record's `formatTable` carries, stays open. *Why:* the text and the
  one reader then accept and refuse the same files.

- **Vectors written by hand.** Each row of the table is backed by vectors written by hand to the
  shape its `format_version` documents, with no Terraform run and no recorded output, where §4.5
  said vectors made with the Terraform release that writes it; and §4.5's list of vectors no longer
  speaks of a file recorded and then edited. *Why:* a vector written to the documented shape needs
  no Terraform run to make or remake, and carries nothing a real configuration wrote.

- **`FACTS-ID-LIMIT`.** The registry companion's closed list now holds the code of a batch line's
  id bound (`spec/registry.md` §§10.2, 12), so §4.5 names it that companion's code rather than the
  batch tool's own. It is still not a dialect code, and its rule is unchanged.

**What this amendment leaves open.** How a refusal of §4.5's steps maps to a source outcome (§9.2);
the first table's release number; the kind in either repository reader; and the vectors
themselves, none of which is written yet. (*The next amendment settles the release number, and
moves the reading to a companion of its own.*)

## Amendment of 2026-11-17: the `terraform-file` reading moves to a companion of its own

This amendment records the maintainer's rulings on how the kind's reading is released (issue #365),
made before any specification version carries the kind. The Specification and companion are
amended equally, in §4.5 only; Core is unchanged, and so is every file of the `0.6.0` normative
record.

- **A companion of its own.** The reading of a `terraform-file` source's file, which §4.5 carried
  (its member forms, the reading in seven steps with their codes, the accepted formats, the
  selection, the acquired value, the acquisition record, the batch a reference runtime may write
  and the vectors), moves, unchanged but for the rulings below, to the terraform-file companion,
  `spec/terraform-file.md`, reading `1.0.0`, proposed. It is released under its own selector, the
  scoped tag `terraform-file-v1.0.0`, as released and not yet stable, as the registry companion is
  on `registry-v1.0.0`, and it does not wait for a specification version. §4.5 keeps what is the
  dialect's: the kind's place in version 3, its members, its class, that a malformed declaration
  makes the dialect invalid, and that the reads of §6 turn the acquired value into facts; it cites
  the companion for the rest. *Why:* a release names the bytes of the text it releases, and the
  dialect companion, whose version 3 is proposed, changes with every amendment; dialect version 3
  and a later Core release can cite a released reading rather than carry it, and a reader of the
  file alone, such as the reference runtime's, can be held to it without a preparation.

- **The first table's release.** `1.0.0`, a semantic version, each newly accepted row a patch
  release; the acquisition record's `formatTable` carries it. The rows are unchanged.

- **A refusal's source outcome.** How a refusal of the reading maps to a source outcome (§9.2) is
  deferred: it is defined when dialect version 3 opens, and §4.5 says so. RFC 0038 records the
  proposal among its Unresolved questions. *Why:* the outcome is the dialect's, and version 3 is
  where a reader first prepares the kind.

- **The codes listed.** The companion gives the eight `TF-` codes a table, each with its step and
  severity `error`, unchanged in name and in rule. `FACTS-ID-LIMIT` and `FACTS-DOCUMENT-LIMIT` stay
  the registry companion's.

**What this amendment leaves open.** A refusal's source outcome, until version 3 opens; the kind in
either repository reader; the companion's machine-readable code list and format table, its
vectors, and a second reader of it; and the kind's place in a dialect document, which waits on
version 3.

## Amendment of 2026-12-25: an action receipt's approval citations, dry-run receipt and scope

This amendment answers
[issue #391](https://github.com/Judgment-Pack/judgment-pack-spec/issues/391). As the maintainer's
note on the issue directs, its text follows the reference gateway's decision records ADR-0054 and
ADR-0063, which the gateway built in its releases `v0.39.0` and `v0.41.0`. Where a record and the
gateway's code differ, the text follows the code. The Specification and companion are amended
equally, in §10. The status stays Accepted.

**What changes.** §10 states three optional, signed members of an action receipt and the dry-run
receipt:

1. **`action.approvals`**, the requester's citations of approval records, each by its kind, id and
   digest. *Why:* the issue asks that an action receipt may cite an external approval record under
   the signature. The record's format is left out, as the issue says.
2. **`action.approvalsResolved`**, the gateway's mark that it found each cited record before the
   write. *Why:* ADR-0063 adds it, and the maintainer's note names that record.
3. **`scope`** on an action, with its `scopeSalt`, as acquisitions carry it. *Why:* the issue asks
   that an action receipt names its scope as acquisition receipts do.
4. **The dry-run receipt**, signed under a prefix of its own and accepted by no verifier as an
   action. *Why:* the issue asks that a dry run is told apart under the signature.

§10 also names the refusals a verifier makes of them: `malformed` for a member out of its form or
a dry-run receipt held as a receipt; `signature-mismatch` for a member added after signing, for an
action's members signed under the dry-run prefix, and for a dry-run receipt signed under the
receipt prefix; `key-mismatch` for a dry-run receipt whose `keyId` or `alg` is not the pinned
key's; `seal-scope-mismatch` for an action of another scope than its session's seal; and `action-reconciliation-unresolved` for a read-back of another
scope than its action. ADR-0054 gives a dry-run's action seven members; ADR-0063 adds
`approvalsResolved`, and the gateway's code reads it, so §10 does too.

**What does not change.** No preparation reads the output side, and no conformance class reads
these members. Core `0.6.0`, its schema, its text and its corpora are unchanged, and so is every
file of the `0.6.0` normative record. No vector of any corpus changes its verdict. A receipt
without the members verifies as it did before. The release is `v0.6.2`, a same-selector patch
release.

**Conformance.** Twenty-seven vectors are staged in `conformance/action-receipt/`, in no corpus:
a valid case of each member, a read-back of the same scope as the control, and a case of each of
these refusals: `malformed` for a citation's digest, kind or `id` out of its form, an `id` given twice, an
entry with a fourth member, an empty list or one of nine entries, `approvalsResolved` of `false` or
without `approvals`, `scopeSalt` without `scope`, a `scope` out of its form, a dry-run receipt held
as a receipt, and a dry-run receipt carrying `adapter`, `scopeSalt` or an action receipt's members;
`signature-mismatch` for a citation added after signing, an action receipt's members signed under
the dry-run prefix, and a dry-run receipt signed under the receipt prefix; `key-mismatch` for a
dry-run receipt whose `keyId` names another key; `seal-scope-mismatch`, twice; and
`action-reconciliation-unresolved`. Three refusals have no vector yet: a dry-run receipt whose
action carries `observedAt` or `delivery`, and one whose `alg` is not the pinned key's. An `id` or a
`scope` out of its form is shown by its length alone.
ADR-0054 placed no vectors in this repository; the issue asks for them here. They are signed under
the gateway's published test seed. Their expected verdicts were written by hand from the gateway's
text, and both gateway verifiers gave each of them before the vectors were frozen. A test holds
each file to the SHA-256 its README records, and each signature to the prefix its verdict rests on.
It also checks the form rules of the approvals, the scope and the dry-run receipt from each
vector's bytes, and holds the result to the stated verdict.

**What this amendment leaves open.**

- A reader of these members in this repository. Neither verifier here reads an action receipt.
- A scoped action's citation of a receipt of another scope. The gateway refuses it before the
  write, and no verifier compares it, so no vector shows it.
- An approval citation whose digest is of its form but names no record. A verifier holds no
  approval record, so it finds a digest out of its form and nothing more. The gateway's check
  against its directory happens before the write, and no vector here shows it.
- What would evidence that a person approved the action
  ([RFC 0014](0014-lineage-record-and-action-binding.md), Unresolved 1).
- The reference gateway's later rules for an approval record: a record acted on by one action key
  and within an age, and a decision policy that requires a resolved approval (its ADR-0085,
  proposed). The issue does not ask for them.

## Specification

This section is the text proposed to land: the proposed companion document `spec/dialect.md`, its
§§1–14 word for word, each heading one level down. The companion document adds only its Status,
which says what this RFC's preamble says. Its key words **MUST**, **MUST NOT**, **REQUIRED**,
**SHOULD**, **SHOULD NOT** and **MAY** are to be interpreted as described by BCP 14 when, and only
when, they appear in all capitals.

### 1. Terms and the canonical forms

A **dialect** is a pack's terms spoken in a system's: the declared, reusable translation between a
system and a pack. Its **input side** says how the facts and the evidence availability an
evaluation takes (Core §8.2) are obtained and derived; its **output side**, which is optional, says
how a disposition becomes the arguments of a write (§10). A dialect is declarative — pointers,
types, templates, derivation rules and bindings — and is never code.

The input side is one JSON document, the **dialect document** (§2). A **preparer** applies it, at
one instant, to a **case** — one JSON document, what an operator typed or a caller sent for one
evaluation — and to the **acquisitions** its sources name, and writes a **preparation** (§9): how
each fact and each evidence availability was derived, from which acquisition, under which receipt,
at which instant. The reference preparer is the Runner. A **preparation verifier** (§14) reads a
preparation by recomputing it from the same inputs (§11).

A **source** is one declared acquisition, of one **kind** (§4). An **acquisition** is what one call
for a source returned: for an acquired kind, a gateway's answer and the receipt it signed (§5); for
the case, and for a file the operator selected, bytes the operator supplied. A `research` source's
acquisition is instead the research record the caller assembles from retained responses (§4.3).
Every source has a **class** (§8.2): `asserted`, `record` or `generated`. A **target** is a fact
pointer or an evidence requirement that a source writes.

A **pointer** is an RFC 6901 JSON Pointer. A pointer **resolves** in a value when each of its
tokens names a member or an index that exists; otherwise it yields **absent**, which is not `null`.
A token names an array's element when it is `0`, or a digit other than `0` followed by any digits,
and its value is below the array's length; a token of any other form, or of any length beyond the
array's, names none, and no limit of an implementation's numbers applies to it.

A **timestamp** is a string of the form `YYYY-MM-DDThh:mm:ssZ`, a digit where each letter but `T`
and `Z` stands: UTC, whole seconds. Its **instant** is its count of seconds since
`1970-01-01T00:00:00Z` in the proleptic Gregorian calendar, when the date and time it writes exist:
month `01` to `12`, a day the month has, hour `00` to `23`, minute and second `00` to `59`. A string
of the form that names no time, such as `2026-02-30T00:00:00Z`, has no instant, nor has any other
string.

Hexadecimal is lowercase throughout. A **digest** is the string `sha256:` followed by 64
hexadecimal characters; the **digest of** some bytes is that string for their SHA-256. A **key** is
the 32-byte encoding of an Ed25519 public key, written as 64 hexadecimal characters; its **key
identifier** is the first 32 hexadecimal characters of the SHA-256 of the 32 bytes. A key is held to
the key rule of the checkpoint witness statement, its §5, before anything signed under it is read,
and a signature to the equation of that section: RFC 8032's check without the cofactor, with a
canonical scalar.

**Reading a document.** Every JSON document this document names — a dialect, a case, the
acquisitions, the profiles, a preparation, a record — is read strictly: exactly one JSON value
(RFC 8259), with only whitespace around it; no member name given twice in one object; every string
well-formed Unicode, a lone surrogate written as an escape included. A document that is not so
read is refused (§11). A number is read as its literal, its characters kept: a reader that reads a
number as a binary floating-point value and writes it again does not read it as this document
does. Every object this document defines is closed: a member it does not list is refused, and so
is a member it lists that is of another type or form. Member names are matched exactly, so a name
that differs from a listed one only by case is an unknown member.

**Integers.** An **integer** is a number whose literal is an optional `-` followed by `0`, or by a
digit other than `0` and any further digits, with no fraction and no exponent, and whose value is
from −(2⁵³−1) to 2⁵³−1. `-0` is an integer, and wherever a preparation carries one it keeps its
literal (§9.5). `1.0`, `1e2` and `9007199254740992` are not integers.

**The gateway canonical form**, `canon`, of a value is the canonical form of the checkpoint witness
statement, its §1, which is the gateway's (gateway §1.1). Its domain is objects with no member name
given twice, arrays, well-formed strings, integers, `true`, `false` and `null`. Its output orders
an object's members by the code points of their names, keeps an array's order, has no whitespace,
writes a string as raw UTF-8 with only `"` and `\` and the characters below U+0020 escaped (`\"`,
`\\`, `\b`, `\f`, `\n`, `\r`, `\t`, and `\u00` with two hexadecimal digits for every other one),
and writes an integer in decimal digits, `-0` as `0`. A value outside the domain, a number that is
not an integer above all, has no `canon` form and no digest. Every digest of §§2–8 is the digest of
a value's `canon` bytes: a dialect's, a profile's, a read's, an acquisition's result's, and the
commitment to a request.

**The preparation's canonical form** (§9.5) is another form, the one a preparation is digested in:
it escapes `&`, `<`, `>`, U+2028 and U+2029, and keeps each number's literal. The two forms are
never interchanged.

### 2. The dialect document

The root MAY carry `profile`, `base` by default or `extended`, independently of source
connection profiles. [Core §4.1](../spec/judgment-pack-core.md#41-document-ceiling-profiles)
defines its ceiling table, admission, `profile-unsupported` refusal and byte-identity rules.
The numeric resource bounds here state base values; extended uses that table. An unknown
profile is `input-malformed`. The bundled verifiers support only base.


The dialect document is one JSON object. Its version 2 is the Runner's mapping v2 document: a
mapping v2 document the Runner accepts is a version-2 dialect document, with the same bytes and the
same digest. The one exception is a request's `query` under a profile whose adapter is the gateway's
`adapter-http`, which the Runner holds to the rules of a template alone and this document to string
templates as well (§4.1). Version 3 (§4.3, §4.4) is read by the reference Runner since its pull
request 83, released in `v0.12.0`: it prepares an `operation`, bound or unbound and bound at import,
and a `selected-file`, and refuses by name each of the other four kinds that version 3 first
listed; `terraform-file`, listed since, it does not know (§4.5).

| Member | Form | Meaning |
| --- | --- | --- |
| `profile` | `base` or `extended`, optional | document ceiling profile, default `base` |
| `version` | the integer `2`, or `3` (§4.3, §4.4) | the dialect version, per which the source kinds (§4) and every form of this document are closed |
| `case` | an object (§3), REQUIRED | the case's parameters, and the facts and evidence copied from the case |
| `sources` | an array of at most 16 sources (§4), optional | absent is the empty array |
| `admits` | an object (§8.2), optional | the classes a target admits, where they are not the default |
| `unmapped` | an array of distinct pointers, optional | fact pointers a pack reads that the author acknowledges are not mapped |
| `unmappedEvidence` | an array of distinct non-empty strings, optional | evidence requirements a pack declares that the author acknowledges are not mapped |
| `provider` | the string `""`, optional, of version 2 only | a member of the Runner's version-1 mapping, which its encoding of a version-2 document carries empty |
| `facts`, `evidence` | `null`, optional, of version 2 only | the same |

`unmapped` and `unmappedEvidence` are for review of a dialect against a pack's inventory (Runner,
"Release checks, runtime and offline verification"): no preparation reads them, and a verifier
holds them to their form and to nothing else.

The **dialect digest** is the digest of the document's `canon` bytes, every member it holds
included. The same document with an optional member written out, as the Runner's encoding writes
`provider`, `facts` and `evidence`, or left out, has another digest: a verifier takes the document
as it was given and adds or removes nothing. A document outside the `canon` domain is refused.

**Version 3 is written one way.** `provider`, `facts` and `evidence` are members of version 2 alone:
a document of version 3 carries none of them, and one that names one is refused. And version 3 is
held to the reference Runner's encoding rule: the Runner keeps a document of version 3 only as its
encoding writes it, and its encoding leaves out a member it holds empty where the member is optional
and of an array or object type that it omits when empty. So, in version 3, `sources`, `unmapped` and
`unmappedEvidence` written as the empty array, and the case's `parameters`, a source's `parameters`,
and the `facts` and `evidence` of `admits` written as the empty object, are refused, since a document
so written would be kept under another digest than its own. Every other member written empty is kept
as written and read: `admits` itself, a copy's `facts` and `evidence` (§6.2), and the members of the
kinds of §4.3, `query`, `body` and `headers` among them. (No vector decides either refusal.)

Version 1 is no dialect: the Runner's version-1 file mapping has no preparation. The numbering is
the Runner's, kept so that every mapping v2 document is a version-2 dialect document byte for byte.

### 2.1. Named artifact formats

The amendment recorded in RFC 0021 adds two explicitly selected formats, `2.0.0` and `3.0.0`.
Neither is an alias for an integer format. Historical documents and their digests stay unchanged.
A document in either named format has these REQUIRED root members, instead of the integer
`version` of §2:

| Member | Form | Meaning |
| --- | --- | --- |
| `formatVersion` | exactly `"2.0.0"` or `"3.0.0"`, or `"4.0.0"` or `"4.1.0"` (§2.2, §2.3) | selects the translation forms of integer version 2 or 3 respectively, with the identity and encoding rules here; `"4.0.0"` selects version 3's with §2.2's additions; `"4.1.0"` selects `"4.0.0"`'s with §2.3's additions |
| `id` | a non-empty string of at most 1024 UTF-8 bytes, with no ASCII control character, space or DEL | stable, opaque artifact-series identifier; compared as written, without URI, Unicode or case normalization |
| `version` | a string matching `(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)` in its entirety | independent artifact version, using Core's three-component grammar |

A URN is RECOMMENDED for globally published ids, for example
`urn:judgmentpack:dialect:company-qualification`. The id is not resolved or fetched. The format
selector and artifact version are independent: `formatVersion: "3.0.0"` with `version: "0.1.0"`
is valid. Decimal components are compared by their mathematical integer values, without rounding.
No prerelease/build suffix, leading zero, number/string coercion or assumed major-version
compatibility is allowed. An unknown selector is refused; a reader MUST NOT guess a legacy format.
An integer-format document MUST NOT carry `formatVersion` or `id`.

The remaining members have the forms of the selected family. In **both** named formats, the
version-3 encoding rule in §2 applies: no root `provider`, `facts` or `evidence`, and none of the
optional empty arrays/objects listed there. The family-2 source restrictions remain in force in
`2.0.0`; it does not gain unbound or research sources. Identity does not make an unsupported source
executable. No output-side document or pack-free preset is admitted by these input-side formats;
those artifacts need their own format contract and cannot silently share this identity.

The canonical document includes all three identity members. Its digest is over those exact
canonical bytes, never a projection into a legacy format. Changing id, artifact version, format,
source binding or translation content changes that digest. A preparation's integer `version`
remains **2 or 3**, selected by the translation family; it identifies the preparation format,
not the artifact version. A preparation of format `4.0.0` carries `formatVersion` instead (§2.2.6). Its `mappingDigest` commits the complete named document. Historical
preparation bytes and vectors are not rewritten.

Binding (§4.4) keeps the identity members and transforms only the permitted source assignments.
The published document, binding document and derived bound document have separate digests. A
bound derivative is an installation product, not a replacement publication under the same
`(id, version)`. A portable reference to a published artifact carries its `id`, `version` and
published document `digest`; a consumer MUST check all three against the supplied document.
An installation additionally retains the binding and bound-document digest. It MUST NOT resolve
an unpinned latest version or substitute the bound digest for the published digest.

A publication authority MUST keep `(id, version)` immutable within its catalog: different canonical
content under an existing pair is refused. Identical canonical content under the same pair may
return the completed receipt. These requirements govern publication, not document-only validation
or installation binding. An authoring tool MUST NOT claim that document validity proves a fresh
version, publication permission, binding readiness or truth of source data.

Version arithmetic is shared tooling; compatibility classification is an author/reviewer decision.
A compatible correction suggests patch, a compatible addition minor, and a breaking declared
contract major. Passing tests alone do not establish compatibility. No-op saves, draft autosaves,
research, import of records and execution do not create an artifact release. Jobs pin an exact
reviewed release; upgrades are separate operations. Promotion of a pre-1.0 artifact at first job use
is a product publication policy, not a preparation-verifier rule. A product using that policy MUST
publish and pin the promoted content before the job starts, rather than relabeling an existing job.

### 2.2. Format 4.0.0

The amendment of 2026-11-12 (RFC 0018, issue #316), adopted for `specVersion` `0.6.0`, adds a
third named format, `4.0.0`. One of the repository's two readers reads it, and its vectors are
hand-written, under `conformance/dialect/format-4/`, in no corpus; no claim of §14 names it.
Format `4.0.0` is format `3.0.0`'s family, every rule of §2.1 holding, with a rule on the case
(§2.2.1), three parameter types (§2.2.2, §2.2.3), a rule version `2.0.0` (§2.2.4) with
built-in derived values (§2.2.5), and the preparation form that records them (§2.2.6). It has no
integer twin: no integer `version` `4` is defined, and a document whose `version` is `4` is refused
as §2 refuses every version it does not define. Formats `2`, `3`, `2.0.0` and `3.0.0`, their documents, digests,
preparations and vectors, are unchanged, and none of them admits a form this section adds: a
document of one that writes one is refused, `input-malformed`.

A document of format `4.0.0` has §2.1's three REQUIRED identity members, `formatVersion` being
exactly `"4.0.0"`, and every member of §§2–8 keeps its form there, but for these:

| Where | In format `4.0.0` |
| --- | --- |
| `case` (§3) | MAY also carry `rule`, a rule of version `2.0.0` over the case document (§2.2.1) |
| a parameter's type (§3) | also `decimal`, `string-list` or `address-range-list` (§2.2.2) |
| a source's `read.rule` (§6.3) | of version `"1"` or `"2.0.0"` (§2.2.4); a `research` source's read and §6.4's reconciliation keep version `"1"` alone |
| the preparation (§9.1) | `formatVersion`, the string `"4.0.0"`, in place of `version` (§2.2.6) |

A dialect and a pack still name neither the other. The format adds no member that names a
connection, an endpoint or a credential: those remain an installation's, in its binding document
(§4.4) and its trusted profiles (§5.1).

#### 2.2.1 The case's rule

`case.rule`, optional, is a rule of version `2.0.0` (§2.2.4); a case's rule of version `"1"`, or of
any other version, is refused. It derives facts and evidence availability from the case document
without a source: its value read is the case document (§6.1), with no `unwrap`, and its scope is the
case's (§3), the case parameters and `runAt`. The case's `facts` and `evidence` stay REQUIRED, and
either may be empty.

With a rule, the case's read is `{"copy": {"facts": F, "evidence": V}, "rule": R}`, `R` the case's
`rule` as the dialect writes it, and the case's read digest (§6) is that object's. The copy applies,
then the rule, each to the case document, each giving its own claim. The case's targets are the
copy's and the rule's, and §8.1 holds them together: no fact target of the rule may equal, or be a
prefix by whole tokens of, one of the copy's or another source's, nor have one of them as its prefix;
and no requirement may be both the copy's and the rule's. The rule's targets have the case's class,
`asserted`, and its generated influence, `false`, and §8.2 admits them as it admits the copy's.

#### 2.2.2 Parameter types

Format `4.0.0` adds three types to §3's three, which a case parameter, a source parameter and a rule
of version `2.0.0` may declare. A parameter's value not of its type is `parameter-invalid`, as in §3.

- `decimal`: a string matching Core §2.2's decimal grammar as a whole, of at most 128 characters
  under every profile. The length is part of the type, and the type decides answers, not only
  refusals: whether a value is comparable (§2.2.4) and whether it is a coordinate (§2.2.5). It is
  therefore a domain, not a resource ceiling, and like the domains Core §4.1 names it does not
  change with the profile. Core §4.1's row "Dialect decimal string characters", 128 under `base` and
  256 under `extended`, is the ceiling of a research decimal string (§12) and does not apply to this
  type: `extended` raises that ceiling, not this length. A JSON number is not of the type, nor are
  `"1e3"`, `"+1"`, `"01.5"` and `".5"`.
- `string-list`: an array of strings. It MAY be empty, and MAY hold one string more than once.
- `address-range-list`: an array of address ranges (§2.2.3), each a string. It MAY be empty, MAY
  hold one range more than once, and MAY hold ranges of both families. An array holding a string that
  is not an address range is not of the type.

A list parameter's value holds at most 1024 elements under every profile, and each string in it at
most 1024 UTF-8 bytes under `base` and 2048 under `extended` (§2.2.7). A parameter of a new type is
otherwise a parameter as §3's are: a `$param` (§4.1) and a calculator's input (§7) may name one, and
carry its value as written. A `$text` placeholder and a string template under `adapter-http` take
only the types §4.1 names.

#### 2.2.3 Address ranges

An **address** is a string that is an IPv4 or an IPv6 address written as text, and nothing else:

- an IPv4 address is four decimal octets separated by `.`, each `0` or a digit other than `0`
  followed by at most two digits, and at most 255: `192.0.2.1`. `192.0.2.017` and `192.0.2.256` are
  not addresses;
- an IPv6 address is one of RFC 4291 §2.2's three text forms: eight groups of one to four
  hexadecimal digits, in either case, separated by `:`; or fewer groups with one `::`, written once,
  standing for one or more groups of zeros; and, in either, the last two groups MAY be written as an
  IPv4 address of the form above. A zone (`%` and what follows), brackets, a prefix, white space or
  any other character makes a string no address.

An address's **family** is IPv4 when it holds no `:`, and IPv6 otherwise; its **value** is its 32 or
128 bits. An **address range** is an address, `/`, and a prefix length `L`, written `0` or a digit
other than `0` followed by at most two digits, at most 32 for IPv4 and 128 for IPv6, whose bits after
the first `L` are all zero: `192.0.2.0/24`, `2001:db8::/32` and `0.0.0.0/0` are ranges, and
`192.0.2.1/24` is not. An address is **in** a range when the two are of one family and their first
`L` bits are equal. The families never meet: `::ffff:192.0.2.1`, an IPv6 address, is in no IPv4
range, and an IPv4 address is in no IPv6 range, `::/0` included.

#### 2.2.4 Rule version 2.0.0

A rule whose `ruleVersion` is the string `"2.0.0"` is §6.3's rule with the changes below; every rule
of §6.3 that they do not change holds, its match, its last clause, its bounds and the `canon` domain
of its literals among them. Version `"1"` is unchanged, and no other string names a rule version.

A rule of version `2.0.0` is an object of exactly `ruleVersion`, `parameters` and `clauses`, as in
§6.3, and `derived`, optional, an array of one to 16 derived values (§2.2.5), which a rule with none
leaves out: `derived` written as the empty array is refused. Each parameter it declares is of one of
the six types (§2.2.2), and in its scope with that type.

**Leaves.** A leaf names exactly one operand: `field`, a pointer into the value read, as in §6.3; or,
for `exists`, `equals`, `equalsParam` and `compareParam` alone, `derived`, the name of a derived value
the rule declares. A leaf whose operand is a derived value that has none (§2.2.5) is a leaf whose
operand does not resolve. Version `2.0.0` has §6.3's conditions and three more, each of exactly the
members shown, `P` standing for the leaf's operand and `N` and `M` naming parameters the rule declares:

| Condition | True when |
| --- | --- |
| `{"op": "aheadWithin", "field": P, "asOf": N, "maxAhead": M}` | `P` resolves to a string with an instant, and `0 ≤ instant(P) − instant(N) ≤` the value of `M`, in seconds |
| `{"op": "compareParam", "field": P, "relation": R, "param": N}` | `P` resolves to a comparable value, and it stands to `N`'s value in the relation `R`: `less-than`, `less-than-or-equal`, `greater-than` or `greater-than-or-equal`, `P`'s value on the left |
| `{"op": "inParam", "field": P, "param": N}` | `P` resolves to a member of `N`'s list, as below |

**A parameter's type is the leaf's form.** In version `2.0.0` a leaf that names a parameter of a type
its member does not take is refused with the dialect, and is never false as §6.3's `freshWithin`
is: `freshWithin`'s and `aheadWithin`'s `asOf` take `timestamp`, and their `maxAge` and `maxAhead`
`integer`; `compareParam`'s `param` takes `integer` or `decimal`; `inParam`'s takes `string-list` or
`address-range-list`; and `equalsParam`'s takes any of the six.

**Comparison.** A value is **comparable** when it is an integer (§1) or a string of type `decimal`
(§2.2.2). Two comparable values are compared by their mathematical value, exactly, with no rounding
and no scale: `"0.750"` is neither less nor greater than `"0.75"`, and `100` is greater than
`"99.999"`. Any other value — a number that is not an integer, a string outside the decimal grammar
such as `"1e3"`, a boolean, `null`, an array, an object — is not comparable: `compareParam` over it
is false whatever its relation, `not` over that is true, and the dialect is not malformed. This is
Core §7.4's ordered comparison, which reads only decimal strings and coerces no JSON number, widened
to the integers of §1 alone, which this document reads exactly, their literal kept; every other
number stays outside, as Core keeps every number outside. `equals` and `equalsParam` keep §6.3's
JSON-equal, under which `"0.750"` and `"0.75"` are two strings, not equal.

**Membership.** A value is a member of a `string-list` when it is a string equal, code point for
code point, to one of the list's: no case folding, no Unicode normalization and no trimming, so that
`"Beta"` is not `"beta"`, and the precomposed `é` is not `e` followed by U+0301. It is a member of an
`address-range-list` when it is an address (§2.2.3) in one of the list's ranges. A value of any other
form is a member of no list, and the empty list has no member.

**Claims.** A claim form's `facts` is an array of objects of exactly `pointer`, a fact target, and
one of:

- `from`, a pointer into the value read, as in §6.3;
- `value`, a **literal**: a string, of at most §2.2.7's bound on a literal under the document's
  profile, `true`, `false`, or an integer (§1). `null`, a number that is not an integer, an array
  and an object are refused; a decimal is written as a string;
- `derived`, the name of a derived value the rule declares.

The claim's `facts` is `{}` with, for each entry of the match in order, written at `P` (§8.1):
`from`'s value, as §6.3 writes it, its failures `read-failed`; the literal as the dialect writes it;
or the derived value, an integer, and when it has none the read fails, `read-failed`. Every entry is
applied, so an earlier entry's failure fails the read even when a later entry writes the same
pointer; and a pointer that two entries write holds the later entry's value, and carries the later
entry's `derivation` (§2.2.6). The claim's
`basis` is §6.3's, with, for every leaf evaluated whose operand is a derived value, the fields that
value reads (§2.2.5), whether or not it has one. A claim's literal or derived value adds nothing to
`basis`. A rule's targets are §8's, every pointer of every claim form's `facts`, whatever its kind,
included; `candidateFrom` (§9.3) lists `from` pointers alone, so that a target written only by
literals and derived values has none.

#### 2.2.5 Built-in derived values

A **derived value** is an object of exactly `name`, a non-empty string that no earlier derived value
of the rule has; `builtin`, one of `duration`, `distance` and `speed`; and the members its built-in
takes. The rule computes each, once, before its first clause and in the order it declares them,
from the value read and its parameters, with integer arithmetic alone and no call of any kind. Each
is an integer, or **none**. An **operand** is an object of exactly one member: `{"field": P}`, the
value at `P` in the value read; or `{"param": N}`, the value of a parameter the rule declares, which
MUST be of the type the built-in takes, or the rule is refused.

- `{"name": X, "builtin": "duration", "from": A, "to": B}`, `A` and `B` operands of type
  `timestamp`: `instant(B) − instant(A)`, in seconds, negative when `B` is the earlier; none when
  either does not resolve to a string with an instant.
- `{"name": X, "builtin": "distance", "from": {"latitude": A, "longitude": O}, "to": {"latitude":
  A', "longitude": O'}}`, each of the four an operand of type `decimal`, in degrees, north and east
  positive: the great-circle distance between the two points on a sphere of radius 6371008800
  millimetres, the Earth's mean radius as geodesy gives it to the decimetre, in whole millimetres,
  by the algorithm below. It is none when a coordinate does not resolve to a
  string of type `decimal`, or a latitude is outside −90 to 90 or a longitude outside −180 to 180,
  each bound included in its range.
- `{"name": X, "builtin": "speed", "distance": D, "duration": T}`, `D` and `T` the names of a
  `distance` and a `duration` declared before it: `⌊d / |t|⌋`, in millimetres per second; none when
  either has none, or `t` is `0`. A rule that must tell a zero duration apart tests the duration
  (`{"op": "equals", "derived": T, "to": 0}`) before the speed.

A derived value's **fields** are the `field` pointers its operands name, and, for `speed`, its
distance's and its duration's; its **parameters** are likewise the parameters they name.

**The distance algorithm.** Every quantity below is an integer `x` that stands for `x / S`, with
`S = 10^30`; `Π = 3141592653589793238462643383279`, which is `⌊π·S⌋`; and `H = ⌊Π / 2⌋`. `⌊a / b⌋`
is the quotient of `a` by `b` rounded down, and every quotient below is of numbers at least zero.

1. Each coordinate is the exact rational number its decimal string writes. `Δφ` is the absolute
   difference of the two latitudes; `Δλ` is the absolute difference of the two longitudes, or, when
   that is over 180, 360 less it; all exactly.
2. An angle of `q = n / d` degrees, `d > 0`, is `rad(q, k) = ⌊n·Π / (k·d)⌋`, `k` being 180 for the
   angle and 360 for half of it. Each angle below is from 0 to `H`.
3. For `0 ≤ x ≤ H`, with `x2 = ⌊x·x / S⌋`: `sin(x)` is `t0 − t1 + t2 − …`, `t0 = x` and
   `t(k) = ⌊t(k−1)·x2 / (S·2k·(2k+1))⌋`; and `cos(x)` is the same sum with `t0 = S` and
   `t(k) = ⌊t(k−1)·x2 / (S·(2k−1)·2k)⌋`. Each sum stops before its first term that is `0`, and is
   then raised to `0` if below it and lowered to `S` if above it.
4. `a = sin(rad(Δφ, 360))`, `b = sin(rad(Δλ, 360))`, `c = ⌊cos(rad(|φ1|, 180))·cos(rad(|φ2|, 180)) / S⌋`,
   and `h` is `⌊a·a / S⌋ + ⌊c·⌊b·b / S⌋ / S⌋`, lowered to `S` if above it.
5. `r = ⌊√(h·S)⌋`, the integer square root. Half the central angle, `y`, is `H` when `sin(H) ≤ r`;
   otherwise it is the result of this bisection: `lo = 0` and `hi = H`; while `hi − lo > 1`, with
   `m = ⌊(lo + hi) / 2⌋`, `lo` becomes `m` when `sin(m) ≤ r`, and `hi` becomes `m` otherwise; `y` is
   the last `lo`.
6. The distance is `⌊2·6371008800·y / S⌋`.

Identical points are `0` apart; two antipodal points, and two points 180 degrees apart on the
equator, are `20015114442` apart; and every point at a pole is `0` from every other point at it.

**Its accuracy.** The algorithm is the distance, and its accuracy is a statement about it, not a
tolerance a reader may use: every reader gives the algorithm's integer, exactly. Its arithmetic was
measured against the same sphere's distance computed by another formula, the arctangent form of the
central angle, in decimal arithmetic at 100 significant digits, before step 6's rounding down. Over
5000 pseudo-random pairs of coordinates written to nine decimal places, the two differed by at most
5·10⁻¹⁸ millimetres. Near an antipode the difference is larger, because there the sine that step 5
inverts is flattest, so that a unit of `r` moves `y` the most: at most 2·10⁻⁷ millimetres at the
exact antipodes among fifteen edge cases; at most 2.6·10⁻⁶ millimetres over 400 pseudo-random
pairs within 10⁻⁹ degrees of an antipode, written to twelve decimal places; and 7.7·10⁻⁶
millimetres at an edge case 10⁻¹² degrees from one. The built-in's value is therefore the floor of
the sphere's distance for every input tried whose distance lies more than 10⁻⁵ millimetres from a
whole millimetre, and within one millimetre of it for the rest. This is a measurement over the
inputs tried, not a bound shown for every input; the reference,
`tools/dialect_builtins_reference.py`, repeats it, and fails at a difference of one micrometre.
The model is a separate matter: a sphere differs from the Earth's ellipsoid by up to about 0.5
percent of a distance, so the built-in gives a distance on the sphere, not one on the Earth.

#### 2.2.6 The preparation of format 4.0.0

A preparation of a dialect of format `4.0.0` has `formatVersion`, the string `"4.0.0"`, in place of
§9.1's `version`, and every other member §9.1 gives it; `verification` and the binding's `kind`
(§9.5) are unchanged. It differs from a preparation of version 3 in these alone:

- **The case outcome.** When the case has a rule, the case's outcome (§9.2) also carries `rule`, an
  object of exactly `claim`, the rule's claim (§2.2.4); `status`, its `acquisitionStatus`; and
  `reason`, its `reason`. The outcome's `claim`, `status` and `reason` stay the copy's.
- **Lineage.** The case's entries (§9.3) are its copy's, in §9.3's order, then its rule's, in the
  same order; a rule's entries have the rule's claim's `status`, `reason` and `basis`, and the case's
  read digest.
- **`derivation`.** Each lineage entry of a target of a rule of version `2.0.0`, the case's or a
  source's, carries `derivation`, how the match wrote it: `{"by": "pointer", "from": Q}`, copied from
  `Q`; `{"by": "literal"}`, a literal, as is every requirement of the match's `evidence`;
  `{"by": "builtin", "builtin": B, "derived": X, "fields": F, "parameters": N}`, the derived value
  `X` of built-in `B`, `F` and `N` its fields and parameters (§2.2.5), each distinct and ordered by
  code point; or `{"by": "none"}`, when the match does not write the target. A pointer that two
  entries of the match write carries the later entry's (§2.2.4). A read that was not applied has no
  match, and each of its targets carries `{"by": "none"}`: every target of a skipped source (§9.2),
  and of a source whose calculator did not compute (§7), the requirements that §7's claim marks
  `unknown` included. An entry of a copy, or of a rule of version `"1"`, carries none.
- **The parameters used.** Each outcome's `parameters` (§9.2) gives every parameter of its scope its
  value as written, every element of a list included, so the preparation's digest commits each value
  a rule compared, and a recomputation from another value differs (§11, finding 5).

The reading of such a preparation differs too. `unsignedParameters` belongs to the reading (§11),
not to the preparation, which has no member for it. In format `4.0.0` it has, before any source's,
an entry for the case when its rule has a target and names a parameter, `{"source": "case",
"parameters": L, "targets": T}`, `L` each such parameter as `{"name", "kind"}`, ordered by name, of
kind `case`, or `runAt` for `runAt`, and `T` the number of the rule's targets. In format `4.0.0` the
parameters a rule names are also `aheadWithin`'s `asOf` and `maxAhead`, `compareParam`'s and
`inParam`'s `param`, and each `param` operand of a derived value the rule declares, whether or not a
clause reads that value.

#### 2.2.7 Bounds and refusals

- These are the format's bounds; §2.2.2 and §2.2.4 point here. A rule declares at most 16 derived
  values; a literal is at most 8192 UTF-8 bytes under `base` and 16384 under `extended`, Core §4.1's
  row "Dialect text value bytes"; and a list parameter's value holds at most 1024 elements, each
  string of it at most 1024 UTF-8 bytes under `base` and 2048 under `extended`, Core §4.1's row
  "Dialect text-list item bytes". Core §4.1's table has no row for the number of derived values or
  of a list's elements, and until it has one these two maxima are the same under every profile. A
  `decimal`'s 128 characters are its type's (§2.2.2), not a bound, and the same under every profile.
  The bundled verifiers support only `base` (§2): each refuses a document of the format that
  §11's phase 0 finds declaring `extended`, `profile-unsupported`, before it measures any of these.
- A reader of the format measures the derived values and the literals, and §12's counts over the
  case's rule, in §11's phase 3, wherever measurable before any form. A list parameter's elements and
  their bytes are measured when the parameter takes its value, during recomputation and before its
  type is checked, as an unwrapped string's bytes are (§11). Over any of these maxima the reading is
  refused, `input-over-bound`; a `decimal` over its characters is not of its type,
  `parameter-invalid`. Every form this section gives, written otherwise, is `input-malformed`.
- **A reader that does not read the format.** One written to the text before this amendment defines
  no format `4.0.0`: it takes §11's phases 0 to 3 as for any document, so that a document of the
  format with 17 sources is `input-over-bound` to it, and refuses one that passes them in phase 5, as
  an unknown selector (§2.1), `input-malformed`. One written to this text that does not read the
  format takes §11's phases 0 to 3 as for format `3.0.0`, and refuses the document `version-unread`
  in phase 4, before any form. Neither reads anything more of it, and neither changes its answer to
  any document of an earlier format.

What a rule of version `2.0.0` establishes, and what it does not, is §13's.

### 2.3. Format 4.1.0

The amendment recorded in RFC 0033 (issue #328), accepted on 2026-11-16, adds a fourth named
format, `4.1.0`: format `4.0.0` with a paged `operation` source. One of the repository's two
readers reads it, and its vectors are hand-written, under `conformance/dialect/format-4.1/`, in no
corpus; no claim of §14 names it. The reference Runner prepares paged sources since its pull
request 299 (`v0.34.0`); none of its tests is claimed here.

#### 2.3.1 The format

Format `4.1.0` is format `4.0.0`'s family, and every rule of §2.1 and §2.2 holds in it. It adds the
forms below and nothing else:

| Where | In format `4.1.0` |
| --- | --- |
| an `operation` source (§4.1) | MAY carry `paging` (§2.3.2) |
| the acquisitions (§5.2) | a paged source's member is `{"pages": [...]}` (§2.3.4) |
| §11, phase 4 | names `"4.1.0"` beside `"4.0.0"` (§2.3.11) |
| the preparation (§9) | `formatVersion` `"4.1.0"`; a paged source's outcome, lineage and citations (§2.3.8) |
| §11, phase 3 | measures `maxPages`, the number of `pages`, and each page's `result` nesting (§2.3.7) |
| §§2.1, 5.2, 9, 11, 12, 13 and 14 | the passages that name format `4.1.0` |

In a document of format `2`, `3`, `2.0.0`, `3.0.0` or `4.0.0`, `paging` is a member §4.1 does not
list, `input-malformed`, and so is an acquisitions member that has `pages`. Phase 3 measures none of
them in such a document (§2.3.7), so past phase 4 its answer is that refusal in phase 5, whatever
their size or nesting.

#### 2.3.2 Declaring paging

In format `4.1.0` an `operation` source MAY carry `paging`, an object of exactly:

| Member | Form | Meaning |
| --- | --- | --- |
| `next` | a pointer (§1), not `""` | where, in each page's value read, the next reference is read |
| `noNext` | `"absent"`, `"null"` or `"empty-string"` | the one spelling of `next`'s member by which a page names no next reference: the member absent, `null`, or `""` |
| `fills` | a pointer, not `""` | the member of the request that the next reference fills |
| `items` | a pointer | where, in each page's value read, the page's records are: an array |
| `maxPages` | an integer of at least 1, and at most Core §4.1's "Dialect retained responses" (64 under `base`) | the most pages the loop reads |

A source that carries `paging` is a **paged source**, and a **page** is one of its acquisitions:
one call, one result and one receipt. A page here is not §5.1's constrained page, a web page read
by URL.

- `paging` is never on a source that has `calculation` (§7): `input-malformed`. No other kind takes
  it. An unbound operation (§4.4) may carry it, and binding leaves it as written.
- `fills`'s parent, the pointer without its last token, MUST resolve, in the source's `arguments` as
  the dialect writes them, to an object that is not a template form and lies within no template
  form. Its last token names a member of that object, which the object may or may not hold.
  Otherwise the dialect is `input-malformed`. (The parent is literal, so every page's request has
  it.)
- `paging` is admitted under exactly two kinds of profile, and under each `fills` may name only
  these members of the request:
  - a profile of shape `mcp`: a member within the tool call's `arguments`. `fills`'s first token is
    `arguments`, and it has at least a second. It never names `tool`, nor `arguments` itself.
  - a profile of shape `http` whose `adapter.name` is exactly `adapter-http`: a member of `query`,
    where `fills` is two tokens, the first `query` (§4.1 leaves no longer one formable: `query`'s
    members are string templates, so the parent of a longer `fills` under `query` is no object,
    `input-malformed` by the rule above); or a member within `body`, where
    `fills`'s first token is `body`, it has at least a second, and `body` is an object. It never
    names `method`, `path`, `query` itself or `body` itself.

  A paged source under any other profile is `profile-mismatch` (§4.1, §5.1), as any request that
  does not fit its profile is: shape `airbyte`; shape `command`; and shape `http` under any other
  adapter, a connection's request `{connection, revision, read, …}` among them. So is a `fills`
  that names any other member under the two profiles above. *Why:* a connection's request is held
  out because its members are known by their form to choose what is read: the connection, its
  revision and its read. Under the two profiles admitted, the tool, the method, the path and the
  endpoint lie outside every member `fills` may name: the profile's `tools`, the template and
  check 3 pin them. So no next reference can choose the next call's tool, method, path, endpoint or
  host. It can choose whatever else the filled member means. The dialect knows no more of what a
  member within a tool's `arguments` or a request's `query` or `body` means than it knows of a
  connection's members: under `mcp` an argument may select the scope or the read as well as
  continue one, and so may a `body` member. The next reference is the source's content, and the
  member it fills carries what the source wrote. The dialect author chooses `fills`, as they choose
  the template, and SHOULD name only a member that the tool or the service defines as an opaque
  continuation of the same read, such as a page token. A `query` member stays one query value only
  because the adapter encodes each value it writes into the URL, so that a reference holding `&` or
  `=` adds no parameter; the reference gateway's `adapter-http` does, and no verifier checks it.
- A `maxPages` that is not an integer (§1), or is below 1, is `input-malformed`, in phase 5,
  whatever its magnitude. Not an integer: a string, `true`, or a number such as `1e3` or `2.0`,
  which §1 already refuses, since the dialect is then outside the `canon` domain. An integer above the row under the
  document's profile is `input-over-bound`, in §11's phase 3 (§2.3.7).
- A `noNext` of another value is `input-malformed`.

The read digest (§6) stays the digest of `read`. `paging` is committed by the dialect digest, as a
request's template is.

#### 2.3.3 The requests

The first page's request, `Q0`, is the source's request (§4.1). For `i` from 1, `Qi` is `Q0` with
the member that `fills` names set to `ri−1`, the next reference that page `i−1` named. The member is
replaced where `Q0` holds it and added where it does not, and nothing else in `Q0` changes. A next
reference is carried as the JSON string it is: it is never parsed, split, or rendered into another
member. Since `Q0` is in the `canon` domain and a string is, so is every `Qi`.

A change query names in `fills` the member its first page takes from a case parameter, and later
pages replace it. A time window whose start and end are case parameters names a member that `Q0`
lacks, and the second page adds it.

#### 2.3.4 The pages and their checks

A paged source's member of the acquisitions is `{"pages": [P0, P1, ...]}`, exactly, of at least one
element. Each `Pi` is `{"result": R, "receipt": E, "salts": S}`, exactly, the form that §5.2's
`response` has, and is the gateway's acquire answer for call `i`, as the preparer kept it. For a
paged source, a member that has `response` is `input-malformed`, and so is a member that has
`pages` whose name is not a paged source's, a name of no source among them; §5.2's form holds for
every other member, as in format `4.0.0`. A member that has both is of neither form, and is
`input-malformed` for every source. More elements than the "Dialect retained responses" row allows is
`input-over-bound`, in phase 3 (§2.3.7).

A skipped paged source that has a member is `acquisition-unexpected` (§5.2), as any skipped source
is, and is not walked. Otherwise a verifier walks the pages from `i = 0`, finishing each page
before it takes the next. Each page gives its findings in this order:

1. When the acquisitions hold no `Pi`: `acquisition-missing`.
2. §5.2's checks 1 to 5 on `Pi`, under the source's profile, with check 4 opened over `Qi`:
   `acquisition-invalid`. Check 1's refusal of `pageItems` holds for every page. Since the rule in
   step 4 reads `prevSignature`, check 1 holds it to its form (gateway §1.2a), and to gateway §1.2's
   rule within the receipt: `null` when the receipt's own `callIndex` is `0`, and a signature
   otherwise. So a signature at call 0, or `null` after it, is `acquisition-invalid` here, before
   step 4 reads the chain.
3. §5.2's times, for each page against `verifiedAt` under the source's `maxAge`:
   `acquisition-stale`.
4. The page's session: `Ei.sessionId` is `E0.sessionId`; `Ei.callIndex` is `i`; `Ei.prevSignature`
   is `null` for `i = 0`, and `Ei−1.signature` otherwise. For `i = 0` also, no receipt of an earlier
   source names `E0.sessionId`. Otherwise: `acquisition-sessions`.
5. The page's value read, `vi`: §6.1's `unwrap` applied to `R`. Then, in this order: `items` MUST
   resolve in `vi` to an array, and then `next`'s parent to an object; otherwise `read-failed`.
   Then the member that `next` names is read. When it is spelled as `noNext` declares (absent,
   `null` or `""`), it names no next reference. When it is a string that is not `""`, that string
   is `ri`, and its bytes are then measured (§2.3.7). Anything else is `read-failed`: a value of
   another type, `null` or an absent member when `noNext` declares another spelling, and `""` when
   `noNext` is not `"empty-string"`. So a page whose `items` is not an array is `read-failed`
   whatever its reference's size, and only a reference is measured.
6. When page `i` names no next reference, the loop ends there, and its **end** is `no-next`. When
   it names one and `i + 1` is `maxPages`, the loop ends there, and its end is `bound`: `ri` is not
   followed, so it is measured for bytes in step 5 and not checked for repeats, since no page is
   read with it. Otherwise an `ri` equal to an earlier page's reference, or to the string `Q0`
   holds at `fills` when it holds a string there, is `read-failed`, because the loop would read a
   page it has read; and the walk takes page `i + 1`. Two references are equal when they are equal
   code point for code point, as §2.2.4 compares a string with a list's: no case folding, no
   Unicode normalization and no trimming, so that a precomposed `é` and `e` followed by U+0301 are
   two references, each followed.

After the walk, an element of `pages` after the last page the walk took is `acquisition-unexpected`.
The joined value is formed, and its nesting measured (§2.3.7), after that check. Then the
source's read is applied to the joined value (§2.3.6), giving `read-failed` as §6 gives
it.

**The sessions across sources.** §5.2's two forms hold, as written, over the receipts of the
sources that are not paged. A paged source's session is its own: a receipt of another source, a
`research` source's retained responses and its record's own receipt among them, that names it is
`acquisition-sessions`, at the first such receipt in the order of `sources`. Step 4
holds the same in the other direction. The pages are calls `0` to `n−1` of that session, chained by
`prevSignature`. *Why:* only a session of its own lets the call indexes and the chain show that no
call came between two pages. The gateway already holds `callIndex` contiguous and the chain in
order (gateway §1.2), so a sequence that passes here is one the gateway's own verifier walks.

**`prevSignature` at odds with its receipt's call index.** A receipt whose `prevSignature` is a
signature at `callIndex` `0`, or `null` at a later one, departs from gateway §1.2 within itself,
before any other page is read, and is check 1's, in step 2: `acquisition-invalid`. *Why:* the
receipt's own members show the departure, so it is a receipt not of its form, and the earlier check
finds it; step 4 keeps what only a comparison shows, of a page with the pages before it or with its
position: another session, a gap, an order, or a chain that does not join. A receipt of `callIndex`
`0` and `prevSignature` `null` at a later position is of its form, and step 4's (the vector
`paged-call-index-reordered`).

**A known limit: a key rotated within a session.** Check 2 holds every page under the profile's
one `publicKey`. A gateway that rotates its key between two pages of one session signs the later
pages under a key the profile does not name, and the first of them is `acquisition-invalid`. The
preparer reads the source again from page 0 in a new session, under a profile of the new key. A
profile names one key, and format `4.1.0` adds none.

**Each departure and its finding.** No new finding or refusal is needed:

| Departure | Answer |
| --- | --- |
| a page's request is not the one formed from the case and the page before | `acquisition-invalid` (check 4) |
| pages retained in another order than their calls | `acquisition-invalid` at the first misplaced page, whose receipt commits another request |
| a gap in call indexes, or call indexes that are out of order while the requests are in order | `acquisition-sessions` |
| a page from another session, or a broken `prevSignature` chain | `acquisition-sessions` |
| a paged source's session that is shared with another source | `acquisition-sessions` |
| a page retained after one that named no next reference | `acquisition-unexpected` |
| more pages than `maxPages` | `acquisition-unexpected`; over the row, `input-over-bound` |
| a page the loop calls for that is not retained | `acquisition-missing` |
| a next reference of another type or spelled as an end `noNext` does not declare, a repeated one, or a missing `items` array or `next` parent | `read-failed` |
| a page whose `prevSignature` is neither `null` nor a signature in form, a signature at `callIndex` `0`, or `null` at a later one | `acquisition-invalid` (check 1) |
| a page whose receipt carries `pageItems` | `acquisition-invalid` |

#### 2.3.5 The end of the loop

The loop has two ends: a page that names no next reference (`no-next`), or the bound (`bound`).
`no-next` takes precedence: a page at the bound that names none ends at `no-next`. Which end it was
is recomputed by the verifier, and it is retained twice: in the joined value, where a rule can read
it (§2.3.6), and in the preparation's outcome (§2.3.8). So a reader of the preparation alone
knows which one ended the loop. A preparer's deadline, a throttled page that was never answered, or
a source failure is not an end. A preparer stopped by one of these has no preparation. Given its
pages, a verifier answers `acquisition-missing` at the page the loop calls for. The Runner fails
the occurrence at its deadline (RFC 0033, unresolved question 4).

#### 2.3.6 The joined value and the read

The **joined value** of a paged source is the object
`{"end": X, "items": I, "last": L, "pages": N, "values": V}`:

- `X` is `"no-next"` or `"bound"`;
- `I` is every page's `items` array, concatenated in call order, each element as the page holds it;
- `L` is the last page's value read (§2.3.4, step 5), whole: the same JSON value as `V`'s
  element `N − 1`;
- `N` is the number of pages read;
- `V` is `[v0, ..., vn−1]`, each page's value read (§2.3.4, step 5), whole, in call order.

`N` is at least 1, so `L` is always present and `pages` is never 0. The acquisitions member of a
paged source holds at least one page (§2.3.4: `{"pages": []}` is `input-malformed`); the walk
takes page 0 before any other, and a page 0 not retained is `acquisition-missing`; and the reading
ends at its first finding (§11), so the read over the joined value applies only after a walk that
took page 0, and every page after it that the loop called for, without a finding. A skipped paged source is not walked, and
its claim is §9.2's, with no read, so it forms no joined value.

The source's `copy` or `rule` (§6.2, §6.3) applies once, to the joined value, as the value read,
and `unwrap` is not applied again. The claim, its class (the profile's, §5.1), its targets and its
lineage are one source's, as for any `operation`.

**A page's own members are kept.** A page's value read may carry more than its records and its
next reference: a flag that the read is incomplete, a count, a warning. `V` keeps each page's,
so a rule can test any page's flag, at `/values/i` followed by the flag's pointer within the
page, as a rule over an unpaged read tests it at the flag's pointer. The last page's flag is tested
at `/last` followed by the same pointer, `/last/incomplete`, whatever the page count: one clause,
not one per count up to `maxPages`. *Why:* a joined value of `items` alone would let a last page
`{"items": [...], "incomplete": true}` that names no next reference read as a whole read, ending
`no-next`, where an unpaged read of the same answer could test `/incomplete`. And without `last`,
the last page sits at `/values/` followed by an index that a pointer names as a fixed number, so a
rule would need a clause for each count. `L` adds nothing that `V` does not hold: a verifier forms
it again from `V` (§2.3.9), and a reader that sets it to another page's value read reads the
rule over another value, which the vector `paged-last-is-the-last-page` shows
(`conformance/dialect/format-4.1/`).

**Duplicates are kept.** An element that appears on two pages appears twice in `I`, and nothing is
removed or merged. *Why:* the dialect has no record identity. Equality of two JSON values is not
identity: two equal elements may be two records, and one record changed between two pages is two
unequal elements. Removing one would make `I` something other than the pages' bytes in call order,
which is what §13 lets a verifier establish. A source that moves under its reader shows up as
repeats or gaps that no rule of the dialect can tell from data. Neither rule version `1` nor `2.0.0`
has an operator that iterates over records or counts them, so no rule tests for distinct records:
only the pack can, and the pack decides what a repeat means.

*Why one read over the joined value, rather than one per page:* a claim's `acquisitionStatus`,
`reason` and `basis` have no join, and a rule applied to one page cannot see another page's records.
A job reads its window to decide once over all of it, and the pages are where the source cuts its
answer, not where the pack does.

#### 2.3.7 Bounds

- `maxPages`, and the number of pages retained for one paged source, are at most Core §4.1's
  "Dialect retained responses": 64 under `base` and 128 under `extended`. A page is a retained
  response, the same row a `research` source's responses take.
- Each page's `result` is held to §12's nesting of a value a read applies to, 32 levels under
  `base`, as every acquisition's result is: a page is an acquisition (§2.3.4), and §11's phase 3
  measures "the nesting of each acquisition's result".
- These are measured in phase 3, wherever measurable before any form, and only in a document whose
  `formatVersion` is `"4.1.0"`: `maxPages` when it is an integer (§1); and, in every acquisitions
  member that has `pages`, before phase 5 decides whether its source is paged, the number of
  elements of `pages` when it is an array, and the nesting of the `result` of each element that is
  an object with a `result` member. Otherwise phase 3 measures none of them, and phase 5 decides:
  in a document of an earlier format `paging` and a member that has `pages` are `input-malformed`
  (§2.3.1), and so is a `maxPages` that is not an integer, such as `1e3` (§2.3.2). So a page
  whose `result` nests 33 levels is refused `input-over-bound` in phase 3, before any page's
  receipt is checked, whatever its value read would be after `unwrap`, and every reader refuses it
  there alike.
- A next reference is at most Core §4.1's "Dialect text value bytes" (8192 UTF-8 bytes under
  `base`). It is measured when read, during recomputation, as an unwrapped string's bytes are, and
  refused `input-over-bound` with nothing else reported.
- The joined value's nesting, `values` included, is at most §12's value nesting (32 levels under
  `base`). Each page's value read sits two levels below the joined value's root, in `values`, so a
  page whose value read is nested at more than 30 levels is refused here, although its result is
  within the bound. Each element of `items` is a part of its page's value read, and sits two
  levels below the root too; `last` sits one level below it, and holds a value that `values` holds
  one level deeper; so `values` decides. It is measured when the value is formed, after the walk's
  `acquisition-unexpected` (§2.3.4) and before the read applies, as §6.4's combined value is, and refused `input-over-bound` otherwise.
- The dialect, the case and the acquisitions, every page included, stay within §12's combined
  bound, 2097152 bytes under `base`. The dialect has no byte bound per acquisition, and this adds
  none per page. The joined value adds no byte bound of its own: `values` holds each page's value
  read, a part of a retained result, once, `items` holds each record a second time, and `last`
  holds the last page's value read a second time, so the joined value is about twice the pages'
  values read plus the last page's once more, and is bounded by the retained pages.
- The preparation keeps §12's 8388608 bytes, and its `references` are a part of it that page
  content sizes. In §9.5's form a reference grows by up to six times: `<`, `>` and `&` are written
  `<`, `>` and `&`, and a control character other than the five with a short escape
  as `\u00` and two digits. Up to 2 MiB of references can lie within the combined bound, so a
  preparation whose references are mostly such characters can exceed 8 MiB. It fails closed: a
  preparer cannot write it, and a verifier refuses it `input-over-bound` in phase 1. But the
  source's pages, not the dialect, decide whether a read stays within it, and format `4.1.0` adds no
  bound on the references' total.
- The Runner's limits are a preparer's own: 1 MiB per acquisition, which holds for each page, and
  2 MiB per run input, which equals the combined bound under `base`. With full pages a paged read
  holds one or two pages; holding more is RFC 0033's unresolved question 9. The bundled verifiers support
  `base` alone (§2).

#### 2.3.8 The preparation

A preparation of a dialect of format `4.1.0` has `formatVersion` `"4.1.0"`, and is §2.2.6's form
with these additions:

- **The outcome** of an acquired paged source carries `arguments`, `Q0`, as every acquired source
  carries its request, and `paging`: `{"end": X, "pages": N, "references": [r0, ..., rN−2]}`, the
  loop's end, the number of pages, and the next references the loop followed, in call order, `N−1`
  of them. Since `Q0` and `references` give every request, a reader of the preparation alone can
  tell what each page was asked with. A skipped paged source has neither `arguments` nor `paging`
  (§9.2), and no other outcome carries `paging`.
- **Lineage.** Each entry of an acquired paged source carries `receipts`, its pages' citations
  (§5.2) in call order, and no `receipt`: one citation per page, as the Runner's design asks.
- **`cites`.** In a preparation of a dialect that declares a paged source, acquired or skipped,
  `cites` is in the order of `sources`, as it is with a `research` source (§9.1). Each acquired
  paged source adds its pages' citations in call order, a `research` source adds its list, every
  other acquired source adds its one citation, and a skipped source adds none. The order is keyed
  on the dialect, not on what was acquired, so that a skipped paged source changes it as an
  acquired one does: with the paged source skipped and two unpaged sources sharing a session at
  call indexes 1 and 0, in the order of `sources`, `cites` holds the call at index 1 first. §9.1's
  rule for a `research` source reads "in a preparation with one", which leaves the same question
  open for a skipped `research` source, which this section does not settle (RFC 0033, unresolved
  question 13).
- **`unsignedParameters`** (§11). A paged source's acquisition commits a parameter that `Q0`
  commits (§4.1). A parameter carried only at `fills` is committed by the first page's receipt, and
  by none after it. A starting cursor that the case carries from an earlier run is committed so,
  and is not in `unsignedParameters`; that it continues the earlier run is not established
  (§2.3.9).
- **`unsignedFreshness`** keeps one entry per acquired source, `checks` `["acquisition"]`, judged
  for every page.
- `verification` is unchanged: the pages are verified acquisitions, and a session's sealing is not
  established (§2.3.9).

#### 2.3.9 What a paged acquisition establishes

§13 says what a paged acquisition establishes, and what it does not, in its entry "A paged
acquisition, verified", beside that of an acquisition of class `record`.

#### 2.3.10 `pageItems`

§5.2's check 1 stays as written, for every page of a paged source as for any acquisition. A receipt
that carries `pageItems` attests an adapter's page: the adapter paged within one call, by a
continuation it holds, such as `adapter-airbyte`'s stream state. The receipt commits neither where
that paging goes next nor whether the page is the last, so no verifier can form the next request
from it, or tell a whole read from part of one. Its item digests serve a consumer that re-digests
one item it uses (gateway §5a), not a preparation over the whole. A paged source's page is the
whole result of a request the caller formed, which a verifier forms again. `airbyte` stays defined
and not claimable (RFC 0033, unresolved question 10).

#### 2.3.11 Readers that do not read the format

A reader written to a text before format `4.1.0` defines no format `4.1.0`. It takes §11's phases
0 to 3 as for any document, and refuses a document of the format that passes them in phase 5, as an
unknown selector (§2.1): `input-malformed`. A reader written to this text that does not read the
format takes phases 0 to 3 as it takes them for format `4.0.0`, and refuses the document
`version-unread` in phase 4, before any form; phase 4 names `"4.1.0"` beside `"4.0.0"`. Neither
reads more of the document, and neither changes its answer to a document of an earlier format. So a
reader that does not read paging never reads one page of a paged source as a whole read.

### 3. The case and parameters

`case` is an object of exactly `parameters`, an object, optional, absent being the empty object;
`facts`, an array of fact copies; and `evidence`, an array of evidence copies (§6.2). The case is
the source named `case`, of class `asserted`: what `facts` and `evidence` copy from the case
document is what the operator supplied.

A **parameter** has a name, a type and a value. The types are `string`, a JSON string; `integer`,
an integer (§1); and `timestamp`, a string that has an instant (§1). Format `4.0.0` adds `decimal`,
`string-list` and `address-range-list` (§2.2.2). A name is a non-empty string, and `runAt` is
reserved.

- A **case parameter** is declared in `case.parameters` as `"name": {"pointer": P, "type": T}`,
  exactly those two members. Its value is the case document's value at `P`, which MUST resolve and
  MUST be of type `T`; otherwise the preparation fails, `parameter-invalid`.
- A **source parameter** is declared in a source's `parameters` (§4) as
  `"name": {"from": S, "pointer": P, "type": T}`, exactly those three members. `S` names a source
  earlier in `sources`, and `P` is a fact target of `S` (§8). Its value is the value at `P` in the
  facts of `S`'s claim (§6), taken only when that claim's `acquisitionStatus` is `resolved` and it
  gives a value at `P`. When it does not — `S` was skipped, its claim is not `resolved`, or it gives
  no value at `P` — the source that declares the parameter is **skipped** (§9.2). A value that is
  there and is not of type `T` fails the preparation, `parameter-invalid`. A source parameter
  cannot have the name of a case parameter, and `S` cannot name the source that declares it or a
  later one.
- **`runAt`** is in every scope, of type `timestamp`. Its value is the preparation's `verifiedAt`
  (§9.1). A derivation rule may read it (§6.3); a request template that names it is refused (§4.1).

A source's **scope** is the case parameters, its own source parameters, and `runAt`, at most 64
parameters. The case's scope is the case parameters and `runAt`, which the case's rule reads in
format `4.0.0` (§2.2.1).

### 4. Sources and their kinds

A source is an object with these members, and those its kind adds:

| Member | Form | Meaning |
| --- | --- | --- |
| `name` | a non-empty string, not `case`, distinct among the sources | the source's name, which its outcome, its lineage entries and its acquisition carry |
| `kind` | a kind of the document's version | what is declared, and how it is acquired |
| `parameters` | an object of source parameters (§3), optional | |
| `read` | a read (§6), REQUIRED | how the value acquired becomes a claim |

The kinds (the class a binding takes follows §5.1):

| Kind | Version | Class | What is declared | Vectors |
| --- | --- | --- | --- | --- |
| `operation` | 2 | the profile's | a read of a gateway source of shape `airbyte`, `mcp` or `http` that an input profile pins, and a template of its request (§4.1); in version 3, also unbound (§4.4) | of shapes `mcp` and `http`; in version 3, of shape `mcp` bound and of shape `http` unbound |
| `selected-file` | 2 | `asserted` for `local-file`, `record` for `google-drive` (§5.1) | a document the operator selected (§4.2) | none |
| `http` | 3, proposed | the profile's | a request to a gateway HTTP source: method, path, query and body templates, header names (§4.3) | none |
| `sql` | 3, proposed | the profile's | a statement on a connection, with its bound parameters (§4.3) | none |
| `web` | 3, proposed | `record` (§5.1) | a public page by URL through the gateway (§4.3) | none |
| `research` | 3, proposed | `generated` | a recipe (§4.3), also unbound (§4.4) | none |
| `terraform-file` | 3, proposed | `asserted` | a Terraform plan or state, as `terraform show -json` writes it, read without its sensitive values (§4.5) | none |

A version-2 document that names a kind of version 3, or has an unbound source (§4.4), is refused.
**A kind without vectors is defined, and not claimable**: a verifier's claim names the kinds it
reads (§14), and may name only kinds that the vectors published with its specification version
exercise; and so with the shapes of an `operation`, and with a version. Today the staged vectors
exercise the case and `operation` of shapes `mcp` and `http` in version 2, and in version 3 the case
and `operation` of shape `mcp`, bound, and of shape `http`, unbound and bound at import (§4.4); none
is published.

#### 4.1 `operation`

An `operation` source has, besides the members of §4, exactly:

| Member | Form |
| --- | --- |
| `profile` | a non-empty string: the `id` of an input profile (§5.1) |
| `profileDigest` | a digest: that profile's digest |
| `maxAge` | an integer from 1 to 86400: seconds |
| `arguments` | the template of its request: an object, and not a template form (below) |
| `calculation` | an object (§7), present exactly when the profile is a calculator's |

An `operation` reads a gateway source of an adapter's shape, `airbyte`, `mcp` or `http`, which its
profile's `shape` names; a profile of shape `command` serves none. Its `arguments` are an object,
and not a template form, held to the rules of a template (below); what more its request must be
follows the shape:

- **`mcp`**, a tool call: exactly `tool`, a non-empty string, and `arguments`, a template. `tool`
  MUST be among the profile's `tools`.
- **`http`** and **`airbyte`**: the request the gateway source of that shape takes, as its adapter
  or its connection defines it. The gateway's `adapter-http` takes `{method, path, query, body}`,
  `query` and `body` optional and `query`, when present, an object of string values; a connection
  takes the form its provider documents in the gateway's `adapters/README.md`, such as
  `{connection, revision, read, …}`; and `adapter-airbyte` takes a stream read, `{stream, namespace,
  limit, state}`. These are examples of the forms the gateway defines, and not a closed list: this
  document holds such a request to being an object, to the rules of a template every request has,
  and to the receipt's commitment to it (§5.2, check 4), and not to a set of members. One rule more
  holds `adapter-http`'s `query`: under a profile whose adapter is `adapter-http`, by its
  `adapter.name`, a request's `query`, when it has one, MUST be an object, not a template form,
  each of whose members is a string template. The gateway's `adapter-airbyte` answers every read
  with a page, and an acquisition of a page is not read (§5.2), so no acquisition of shape
  `airbyte` is read today and no vector holds one: the shape is defined, and not claimable.

A **string template** is a string, a `$text`, or a `$param` naming a parameter of type `string` or
`timestamp`. An `arguments` that is not an object, or is a template form, is refused with the
dialect (§11). A request that does not fit its profile — under a profile of shape `command`, any;
under one of shape `mcp`, one that is not a tool call or names a tool the profile does not allow;
under one whose adapter is `adapter-http`, a `query` of another form — is `profile-mismatch`
(§5.1). (No vector decides the shape `airbyte`, a connection's request, `POST`, a `body`, a
template form in `path`, or a request with no `query`.)

**Templates.** A template is a JSON value in which an object one of whose member names begins with
`$` is a **template form**, which MUST be exactly one of:

- `{"$param": N}`, `N` a string: replaced, as a whole value, by the value of the parameter `N`, of
  any type, its literal kept;
- `{"$text": T}`, `T` a string: replaced by the string `T` with each **placeholder** in it replaced.
  A placeholder is `{{`, a parameter name, and the next `}}`; it MUST name an `integer` parameter,
  and is replaced by that integer's decimal digits as `canon` writes it, `-0` as `0`. A `{{` with no
  `}}` after it is refused, and a `}}` outside a placeholder is taken as it is. (No vector decides
  the last two rules.)

Every other value of a template is literal, taken as it is, an object or an array member by member.
A name a template form gives MUST be in the source's scope, and MUST NOT be `runAt`, which no request
can carry. A literal object whose only member's name begins with `$` cannot be written. The
**request** of an `operation` source is its `arguments` instantiated as a template — of shape `mcp`,
`{"tool": tool, "arguments": A}`, `A` its instantiated template — and MUST be in the `canon`
domain.

A request **commits** a parameter when it carries it unambiguously: as a whole value, `$param`,
anywhere in it, or in a `$text` whose placeholders name it and no other parameter. A `$text` whose
placeholders name two or more parameters commits none of them: `{{a}}{{b}}` renders `1` and `23` as
it renders `12` and `3`.

#### 4.2 `selected-file`

A `selected-file` source names a document the operator selected, by its member `provider`:
`local-file`, a file on the operator's machine, of class `asserted`, with no profile, no `maxAge` and
no request; or `google-drive`, a Drive file read through a gateway source that a `drive` input
profile of class `record` (§5.1) pins, with `profile`, `profileDigest`, `maxAge` and `arguments` as
in §4.1, its `fileId` and the consumed selection `grant` resolved from typed case parameters. Its
acquisition is the Runner's selected snapshot (Runner, "Supported input and trust configuration"),
whose form this document does not restate. The kind is defined, and not claimable: no vector holds
one, and a version that admits it to a claim states the snapshot's form first.

#### 4.3 Kinds proposed for version 3

Version 3 is version 2 with five kinds more, the four below and `terraform-file` (§4.5), and with
the unbound source form (§4.4); a document of version 3 has `version` `3`, and so has its
preparation (§9.1). The reference Runner reads version 3 since its pull request 83 (`v0.12.0`), and
prepares its `operation` and `selected-file` as it prepares version 2's. Those four are proposed,
as `terraform-file` is. The reference Runner prepares `research` since
its pull request 97, and twenty-six staged vectors hold it (§11); no preparer writes the other
three, and no vector holds one. Both repository readers read `research`
since judgment-pack-spec#181; neither repository reader reads `http`, `sql` or `web`: each holds
one to its form and refuses it as `kind-unread`; the reference Runner refuses those three by name.
The forms below are what a writer, such as the Desk's inputs or an entry of the Exchange, needs
to declare one; the first implementation's vectors will fix each request's exact bytes, and may
change them. Since version
2's `operation` reads a source of each adapter shape (§4.1), the `http` and `sql` kinds describe how
a request is formed — a body and headers, a statement and its bindings — and not how a configured
source is read. A source of each of these kinds is an object of exactly the members of §4 —
`name`, `kind`, `parameters` (its source parameters, as every source's) and `read` — with `profile`,
`profileDigest` and `maxAge` as in §4.1, and the members its kind names below. A `research` source
instead has §4.4's bound or unbound profile assignments, and keeps `maxAge`. Except for `research`,
each is acquired through the gateway source its profile pins, so §5's checks apply with the shape
the profile names. A `research` source retains responses acquired through the gateway sources
their own profiles pin, as below. The value acquired is read as every value is (§6).

- **`http`**, a request to a gateway source of shape `http` (the gateway's `adapter-http`):
  `method`, `GET` or `POST`; `path`, a template that yields a path under the profile's endpoint;
  `query`, optional, an object of string templates; `body`, optional, a template, refused beside
  `GET`; and `headers`, optional, the names of the headers the profile's source is configured to
  send, for review. A dialect names a header and never its value: values and credentials are the
  gateway's configuration and never a dialect's. The request is `{"method", "path", "query",
  "body"}`, as `adapter-http` reads one.
- **`sql`**, a statement on a connection the profile names, such as the gateway's Databricks
  connection: `statement`, a fixed string and never a template, so that the statement's structure
  and identifiers are fixed; and `bindings`, an array of `{"name", "type", "value"}`, each `value` a
  `$param` form, which the connection binds as the provider's named parameters. `bindings` is not
  `parameters`, which declares the source's parameters as every source's does, so a `sql` source
  can take a value from an earlier source and bind it. No text is substituted into a statement.
- **`web`**, one public page by URL through the gateway's web source (`adapter-web`, shape
  `http`): `url`, a string, or a `$param` form naming a `string` parameter. The request is
  `{"url": url}`, and the value acquired is the attachment record the web source returns.
  Its first reader must hold §5.1's class check, including its refusal; a vector of that refusal
  waits for a Runner that prepares this kind. (No vector decides this.)
- **`research`**, an AI-assisted research recipe, of class `generated`. Besides §4's members,
  `maxAge` and its profile assignments (§4.4), it has exactly `question`, a string template;
  `constraints`, an object in the `canon` domain; `model`, a non-empty string of at most 256 UTF-8
  bytes; `evidence`, an array of non-empty strings, each at most 4096 UTF-8 bytes, describing
  the evidence to retain; `fields`, the requested fields below; and `capabilities`, an array of
  distinct names from the closed set `answer`, `search`, `page`. `answer` is REQUIRED; the others
  name the web capabilities needed. The array follows that order and has one to three entries.
  A published source is unbound (§4.4), carrying no installation identifier.

  The source's request is exactly `{"question", "constraints", "model", "evidence", "fields",
  "capabilities"}`, with `question` instantiated as a template. These members, the fields' order
  and every field declaration, the read and its source order (§6.4), and all supplied profile
  assignments enter the dialect digest (§2). No defaults are inserted. The recipe is recorded,
  never re-executed by verification. Its model and capabilities are checked against the profiles
  then bound (§5.1); this checks declarations, not the actual model or its answer. Each retained
  response's own `request`, below, is what its receipt commits. No model output is produced or
  compared. `evidence` cannot weaken the citation requirements below.

  The source's acquisition is the **research record**, `R`, an object the caller assembles, with
  exactly two members: `fields`, the answers below, and `responses`, an array of at most 64
  retained responses, the AI connection's answers and the web reads retained with it, in the order
  the run made them. Each response is an object of exactly `profile`, `request`, `result`,
  `receipt` and `salts`. `profile` is an object of
  exactly `id`, a non-empty string, and `digest`, a digest, naming the trusted input profile the
  response came through (§5.1). `request` is the request made, an object in the `canon` domain;
  `result` is the returned JSON value; `receipt` and `salts` have §5.2's forms. The receipt's
  `resultDigest` names the result by its digest. The acquisitions carry exactly the responses `R`
  names, by form; a response `R` names whose result bytes the acquisitions lack is
  `acquisition-missing` (§5.2).

  `R` is carried as the source's `response.result` (§5.2), and the source's read (§6) starts from
  `R`, not from each response's result separately. The record's own `receipt` and `salts` are
  present beside `result` in that `response` when `R` came back through a gateway source, and
  absent otherwise. Membership and order in `responses` are the caller's assertion: verification
  uses `R`'s order and does not establish that assertion (§13). A page cited by URL alone is no
  retained response; the claim it supports is the answer's say. Section 5.1 gives the class check
  and its finding. The kind is defined, and not claimable: its vectors are staged (§11,
  §14).

**Requested fields.** A research source's `fields` is an ordered array of 1 to 64 closed objects,
each exactly `{"name", "type", "required", "description"}`. `name` has §4's source-name form: a
non-empty string other than `case`, here bounded to 64 UTF-8 bytes and distinct within this array.
It is a stable identifier, not a display label; changing it changes the contract. `description`
is a non-empty string of at most 2048 UTF-8 bytes. `required` is a boolean: it requires an answer
entry, never a value. `type` is exactly one of the following strings, with these JSON encodings:

- `integer`: an integer in §1's domain, including `0` and `-0`; no fraction or exponent.
- `decimal`: a string of at most 128 ASCII characters in Core §2.2's decimal grammar,
  `-?(0|[1-9][0-9]*)(\.[0-9]+)?`, matching the whole string. A JSON number, exponent, leading
  plus, leading zero or empty string is not a decimal. Signs, scale and trailing zeroes are
  retained: `"1.0"` and `"1.00"` remain distinct strings under §6.3's equality. This adopts Core's
  lexical form only and adds no coercion, units or decimal operators to a rule.
- `boolean`: JSON `true` or `false`, never a string or a number.
- `text`: a well-formed JSON string of 0 to 8192 UTF-8 bytes; the empty string is a value.
- `text-list`: an array of 0 to 64 well-formed strings, each of 0 to 1024 UTF-8 bytes. Order,
  duplicates and empty strings are kept; an empty list is a value, not an absent answer.
- `range`: a closed object of exactly `min` and `max`, both integers as above or both decimal
  strings as above, never mixed; `min` is at most `max` by exact mathematical comparison.
  Comparison uses the decimal digits, never binary floating point, and changes no spelling.
  An equal-endpoint range is allowed. No open endpoint, `null` endpoint or extra unit is allowed.

**Answers.** `R.fields` is an object of at most 64 members, keyed by declared field name. An
undeclared name is refused. Every required field has an entry; an optional field may be absent.
An entry is a closed object with `status` and `cites`, and the conditional `value` or `values`:

- `found`: `value` is present, of the declared type; `values` is absent. `cites` has 1 to 64
  distinct indices into this record's `responses`.
- `not-found`: neither `value` nor `values` is present. `cites` has 0 to 64 distinct indices,
  naming retained responses about the unsuccessful search when any are given.
- `stale`: neither `value` nor `values` is present. `cites` has 0 to 64 distinct indices. The
  caller asserts that an observation was made; it is cited when `cites` names it. No observation
  is a resolved value here.
- `conflicting`: `value` is absent; `values` is an array of 2 to 64 closed objects, each exactly
  `{"value", "cites"}`. Each `value` has the declared type and each `cites` has 1 to 64 distinct
  response indices. At least two values differ under §6.3's JSON equality. Observations remain
  in their recorded order, without choosing one or coercing them. The entry's outer `cites` is
  `[]`; citations belong to each observation and are not replaced by a common list.

An index is an integer from `0` below `responses`' length, written without `-0`; indices in
each citation array are distinct by value. Any other index, a repeated value or a URL in place
of an index is `input-malformed`. This range is a form, not a §12 maximum. An index names the
whole retained response, not a URL, an excerpt id or the preparation's `cites`. Array order is
kept. A cited response with missing bytes still gives `acquisition-missing` (§5.2).
A receipt holds the cited bytes; it does not establish that they support the value. An answer's
status is the caller's assertion. In particular, `stale` describes an observation's currency,
not an exception to receipt freshness: an expired retained
receipt still fails as `acquisition-stale` (§5.2).

The observation vocabulary also admits the contract spellings `present`, `missing` and
`inaccessible`. `present` has the form and meaning of `found`. `missing`, `inaccessible` and
`stale` have exactly `status`, `cites` and a non-empty `reason`, and no `value` or `values`;
`missing` has the meaning of `not-found` with the source's reason made explicit. `conflicting`
keeps the typed `values` and their per-value citations above. A field declaration may add
`cardinality`, `one` or `many`; when absent it is `many` for `text-list` and `one` otherwise.
For the accepted typed-result spelling, the source writes `results` instead of `fields`, never
both. `results` is an ordered array of one to 64 closed objects of exactly `id`, `type`, `required`,
`description` and `cardinality`; `id` has the bounds and uniqueness of a field name; `type` is
`string`, `decimal`, `boolean` or `string-list`; `required` is boolean; `description` has the field
description form; and `cardinality` is `one` or `many`. The research record then carries `results`
instead of `fields`, with the same ids and the explicit states `present`, `missing`, `conflicting`,
`inaccessible` and `stale`. `present` carries `value` and citations; `conflicting` carries the typed
`values` with their citations; every other state carries a non-empty `reason` and no value. The
legacy states `found` and `not-found` are `input-malformed` in `results`; conversely, `fields`
continues to admit its legacy states and does not admit `present`, `missing` or `inaccessible`. The
legacy `fields` spelling above remains readable in version 3 for the staged Runner vectors. Either
spelling is the research kind's typed result contract: identifier, description, exact type and
encoding, required presence and cardinality are declared before execution. A value or list outside
that declaration is `input-malformed`, never coerced. `one` carries one value of `type`; `many`
carries an array of zero to 64 values of `type`, including an array of string arrays for
`string-list` with `many`.

Absence is permitted only for an optional entry and for the conditional members just stated.
`null` is never an entry or a value, including a conflicting value, list item or range endpoint.
It may occur in a retained response's arbitrary result, where it remains evidence, not a typed
answer. Zero, `false` and `""` are present values only of their declared types; none means
`not-found`. A required entry may have any of the four statuses. A missing required entry, wrong
type, unknown member or status, misplaced `value` or `values`, reversed range, repeated field
name or invalid citation is `input-malformed`; exceeding a maximum is `input-over-bound` (§11).
The same rules hold every entry, whether or not the read uses it. (No vector decides this.)

**Reading fields.** In a plain research read, the pointers a copy or rule may read form a closed
list: `/fields`, `/fields/<name>`, `/fields/<name>/value` and its descendants,
`/fields/<name>/status`,
`/fields/<name>/values/<index>/value`, and `/fields/<name>/cites`. The name is escaped as one
RFC 6901 token. A range's endpoints append `/min` and `/max` to `value`; a text-list item appends
its index. These are pointers into `R`, not pack targets. Any other read pointer is
`input-malformed`; `/responses/...` is not readable by a read. Retained responses are for replay.
A copy of a missing `value` writes nothing (§6.2); a rule guards a value with its status and
follows §6.3. A read may retain the whole field entry for review. A plain research read MUST NOT
take a `from` under `values`; that `from` is `input-malformed`, as in §6.4. That section defines
reconciliation's combined value and pointers.
Deterministic sources keep their target declarations and gain no `fields` member.

**Acquisition sources and execution evidence.** A research source may declare
`acquisitionSources`, one to 16 closed objects of exactly `profile`, `version`, `purpose`, `scope`
and `freshness`. The first three are non-empty strings, `scope` is an object in the `canon` domain,
and `freshness` is an integer from zero to 31,536,000 seconds. These are portable, versioned
source-profile identities and request constraints, not vendor configuration. They enter the
research request and dialect digest. The installation binding supplies credentials, connection
ids, provider-specific settings, retries, concurrency, execution allowances and approvals; none
enters the published artifact or its digest.

A research record using `results` has `execution`, a closed object of `resolvedSettings` and
`retainedBytes`; a legacy `fields` record may add the same object.
`resolvedSettings` is exactly non-empty `model`, `profile` and `version` strings and `settings`, an
object in the `canon` domain, recording what the installation actually resolved. `retainedBytes`
is an array of at most 64 closed `{"mediaType", "base64"}` objects and holds the response bytes
used to assemble the typed observations. The bytes, resolved settings, results, observation states
and responses are part of `R` and therefore of its receipt when it has one. Replay validates these
retained bytes and the result contract, then applies the ordinary read and target rules — including
§6.2a conversion, reconciliation and quality — without calling a model or the web. A requested
observation becomes a consumed fact only when the research read names its `/results/<id>` state or
value and writes a target; a declaration alone writes no fact.

Each lineage entry for an acquired `results` research source has `researchExecution`, exactly
`resolvedSettings` and `retainedBytes`. The former repeats the execution record's closed resolved
settings. The latter preserves array order and maps every retained byte entry to exactly
`{"mediaType": M, "digest": H}`, where `H` is the SHA-256 digest of the decoded base64 bytes.
Thus different retained bytes change the recomputed preparation even when the typed result is
unchanged; replay with the earlier preparation gives `preparation-differs` and performs no call.

`R.fields` or `R.results`, every status, value, observation and citation index, and `R.responses`
in its order are all in `R`'s `canon` bytes. The record's receipt commits all of them when present; without
one, results as well as response membership and order are the caller's assertion. The preparation
commits the bound dialect, derived claims and receipt citations in §9's existing form; it gains
no whole-record digest. A change to an unread, unreceipted field need not change that preparation.

#### 4.4 The unbound source form (version 3)

An `operation` that names its profile by its digest pins the installation it was written under: the
gateway's key, its source and authority, its adapter and its endpoint (§5.1). Version 3 gives an
`operation` an **unbound** form, which names instead what an installation binds it to: the catalog
binding and operation it is read through, the shape that serves it, and the record it is written
against. A dialect is published unbound, as an entry of the Exchange holds one, and bound by the
installation that adopts it.

An unbound `operation` source has, besides the members of §4, exactly:

| Member | Form |
| --- | --- |
| `platform` | a non-empty string: a platform of the gateway's catalog, as its binding names it (`platform`) |
| `operation` | a non-empty string: an operation of that binding, as its `operations` name it |
| `shape` | `airbyte`, `mcp` or `http`: the shape that serves the operation |
| `record` | a non-empty string: the program whose answer the read is written against, as a profile's `adapter.name` names it (§5.1) |
| `maxAge` | as in §4.1 |
| `arguments` | as in §4.1 |
| `calculation` | as in §4.1, optional |

It has no `profile` and no `profileDigest`. The catalog's names are the gateway's
(`catalog/README.md`), and a verifier holds them to their form and to nothing else.

**Research binding.** A published `research` source has §4.3's members, including `model` and
`capabilities`, and none of `profile`, `profileDigest` and `webProfiles`: it is unbound. It names
requirements, with no connection id, endpoint, credential or other installation identifier.
Its bound form adds all three members. `profile` and `profileDigest`, as in §4.1, name the AI
profile for `answer`. `webProfiles` is a closed object with exactly the `search` and `page`
capabilities the source requests as keys; each value is exactly `{"profile", "profileDigest"}`,
of those same forms. It has zero to two members and is REQUIRED even when empty. One profile may
serve more than one capability, subject to §5.1's class rule. A source with
only some of the three binding members, or any operation catalog member, is `input-malformed`.
The new required members stay written when empty; §2's one-spelling rule is unchanged.

**The binding document.** An installation binds an unbound dialect with a **binding document**: one
JSON object of exactly `dialect`, the unbound dialect's digest (§2), and `sources`, an object
mapping the name of each unbound source of that dialect, and no other name, to its assignment.
For an `operation` that assignment is exactly `profile`, a non-empty string, and `profileDigest`,
a digest: an input profile of the installation's gateway, by its `id` and its digest. For
`research` it is exactly `profile`, `profileDigest` and `webProfiles`, of the forms above, with
exactly the requested web capabilities. Its digest is the digest of all its `canon` bytes.
It is neither the record's `binding` (§9.5) nor a binding of the gateway's catalog.

**The name `record` carries.** `record` names the program, as a profile's `adapter.name` names it
(§5.1) and as the receipt the gateway writes carries it, and never the name of a result contract in
a gateway's catalog, such as `web-search-v1`. A gateway's catalog that names the program of each
source contract does so beside the contract, under a member of its own, `adapter` (from the
gateway's catalog version 4), for every source of a shape this section admits. An authoring tool
copies that `adapter` into the unbound source's `record`, and never the contract's own `record`. A
source of shape `command` names no program this way and serves no operation (§4.1).

**The bound dialect** is the unbound dialect with the binding applied. For each unbound
`operation`, `platform`, `operation`, `shape` and `record` are removed, and the binding document's
`profile` and `profileDigest` are added; every other member is kept as written. For
`research`, the three assignment members are added, and every other member is kept as written:
there are no operation catalog names to remove, and `model`, `capabilities` and `fields` remain.
It is a document of version 3 with no unbound source, and its digest (§2) is the one a
preparation of it carries as `mappingDigest`. The unbound dialect's digest is the one its
publisher names, as an entry of the
Exchange names `dialect.digest` (RFC 0019 §3); the bound dialect's is the installation's, and one
dialect bound under two installations' profiles has two.

**Verifying it.** A verifier given a dialect with an unbound source is given its binding document
too, and reads the bound dialect as this document reads every dialect, with these added checks. A
binding document whose `dialect` is not the given dialect's digest, or whose `sources` do not name
exactly its unbound sources, is refused with the dialect, as is a dialect with an unbound source
and no binding document, and a binding document beside a dialect with none (§11). For an
`operation`, a profile the binding document names whose `shape` is not the unbound source's
`shape`, or whose `adapter.name` is not its `record`, is `profile-mismatch` (§5.1). A fixture of
an unbound dialect carries the binding document it was recorded under, and verifies against the
bound dialect.

The binding checks of §5.1 hold research too, including a bound dialect given directly. Its AI
profile MUST declare the exact `model` and capability `answer`; each assigned web profile MUST
declare the capability it serves. A profile that declares a model MUST name the source's model.
A missing profile, digest mismatch, missing research declaration, wrong model or missing capability
is `profile-mismatch`; §5.1 gives the class check and its finding.
Extra or missing assignment members, a capability assigned twice, or an assignment for an
unrequested capability is `input-malformed`. No substitution of another model is implicit.

**What it establishes.** Nothing beyond what an `operation` that names its profile establishes
(§13). The binding document is the installation's statement of which profile each source was bound
to. A preparation commits the bound dialect, by its digest, and with it the profile each source was
bound to; it commits neither the binding document's digest, nor the published dialect's digest, nor
the catalog names the binding removes (`platform`, `operation`, `shape` and `record`). Two published
dialects that differ only in those names, bound to the same profiles, have one bound dialect and one
digest. A record that binds the preparation commits what the preparation commits, under the
record's signature, the installation's own key. The reference Runner
writes version 3 since its pull request 83 (`v0.12.0`): it binds an unbound dialect at import, with a
binding document the operator supplies, and records the bound dialect's digest. The staged vector
`unbound-bound-at-import` holds the form, with its binding document; no specification version
publishes it, so the form is not claimable yet (§14). (That vector decides the bound dialect and its
digest; no vector decides the refusals of this section.)

For research, the same commitment holds: the preparation commits only the bound dialect's
digest, including all AI and web profile ids and digests, the model, capabilities, fields and
read. Neither the published digest nor the binding-document digest is added to §9.1. Rebinding
one assignment changes the bound digest. Replay uses the profiles then bound and the retained
bytes, never a live connection or a new model answer; it establishes no answer's correctness
(§13). The reference Runner prepares `research` since its pull request 97; twenty-six research
vectors are staged.

#### 4.5 `terraform-file`, proposed

This kind is the source that [RFC 0038](../rfcs/0038-terraform-file-source.md) proposes. The reading
of the file it names, from the file's bytes to the value acquired, is the terraform-file companion's,
[`spec/terraform-file.md`](../spec/terraform-file.md), reading `1.0.0`, released under its own
selector on `terraform-file-v1.0.0`: this section names the kind, and cites that
text rather than carry it. It is a kind of version 3 (RFC 0038, Unresolved question 1, resolved), proposed
as §4.3's kinds are: a document of version 2 that names it is refused (§4), no preparation reader
implements it, and no vector holds one, so it is defined, and not claimable (§4). As a kind of
version 3 it is also defined in the named formats that select version 3's forms, `3.0.0`, `4.0.0`
and `4.1.0` (§2.1), by that inheritance: a document of one of them that names it was a document of
an unknown kind under the text released with Core `0.6.0`, which a reader of that text still
refuses, and is now one of a kind defined and not claimable. Nothing in those formats changes for a
document that does not name it. In a document of version 3, both repository readers hold a source
of the kind to its form and then refuse it as `kind-unread` (§11), and each refuses a document of
version 2 that names it as `input-malformed` (§4). In a document of format `4.0.0` or `4.1.0`, the
Python reader does the same, and the TypeScript reader, which reads neither format, refuses the
document `version-unread` before any source's form (§2.2.7, §2.3.11). No vector decides it.

A `terraform-file` source has, besides the members of §4, exactly `document`, `select` and
`maxBytes`, a declaration of the companion's form (its §2), with its defaults. Its class is
`asserted`: the caller supplies the file, and binds its path at evaluation time; the dialect names
no path. A source whose declaration is malformed (the companion's §2), `actions` on a `state` or a
malformed `select` among them, makes the dialect invalid (§11).

**Its acquisition.** A source of the kind is acquired by the companion's reading of its file (its
§3): its value is the companion's acquired value (its §6), which the reads of §6 then turn into
facts, and its acquisition record is the companion's (its §7). A refusal of the reading refuses the
acquisition with the companion's code (its §9), and a refusal's source outcome (§9.2) is defined
when dialect version 3 opens. The batch a reference runtime may write from the same value (the
companion's §8) is a product format, not a dialect member. The vectors of the reading are the
companion's (its §12).

### 5. Input profiles and acquisitions

#### 5.1 Input profiles

An **input profile** is an installation's public configuration for one gateway source: an object of
exactly

| Member | Form |
| --- | --- |
| `id` | a non-empty string, distinct among the profiles |
| `publicKey` | a key (§1): the gateway's |
| `class` | `record` or `generated` |
| `source`, `authority` | strings: the gateway's source name and authority label |
| `shape` | `airbyte`, `mcp`, `http` or `command` |
| `adapter` | an object of exactly `name` and `version`, strings, and `digest`, a digest |
| `endpoint` | a string, or `null` |
| `endpointScope` | an optional array of endpoint prefixes (§5.1 below) |
| `tools` | an array of distinct non-empty strings, optional, which a profile of shape `mcp` MUST give and MUST NOT give empty |
| `calculator` | an object of exactly `name` and `version`, strings, optional: the profile is a calculator's (§7) |
| `research` | an optional closed object of `capabilities` and conditional `model`, as below |

Its **digest** is the digest of its `canon` bytes. A calculator's profile MUST be of class `record`
and shape `mcp`. A profile whose key the key rule refuses is refused.

A profile may additionally declare `research`, a closed object of `capabilities` and, exactly
when they include `answer`, `model`. `capabilities` is a non-empty array of distinct names from
`answer`, `search`, `page`, in that order, at most three; `model` has §4.3's form. Web-only
profiles name no model. This whole declaration enters the profile digest. Malformed members
are `input-malformed`; a well-formed profile without the declaration or with unsuitable
capabilities or model is `profile-mismatch` when bound to research (§4.4). This extension
changes no operation binding check and makes no claim about model weights or execution.

**An endpoint constraint.** `endpointScope` is an array of 1 to 32 distinct strings, each at
most 2048 UTF-8 bytes, in the forms below. Distinct means unequal as JSON strings. Order is kept;
no entry is added, removed or rewritten. Its whole value enters the profile digest, so a change
changes every binding that pins that digest. `endpoint` remains REQUIRED and MUST be `null`
when `endpointScope` is present: exactly one endpoint rule applies. Without `endpointScope`, the
profile's form, digest and exact endpoint check are unchanged. A reader written before this
amendment refuses the unknown member as `input-malformed` under the closed profile form. No
profile version member or dialect format selector is added. (The vector
`endpoint-scope-changed-constraint` decides that a changed scope fails the binding's digest,
`profile-mismatch`; no vector decides the other rules here.)

The member is admitted only on shape `http` with `adapter.name` exactly `adapter-web`. If
`research` is present, its `capabilities` MUST be exactly `["page"]`; a `generated` profile
carrying the constraint MUST have that declaration. A `record` profile may omit it. A profile
carrying the member outside these conditions, with a non-null `endpoint`, or with a malformed
scope is `input-malformed`. The member is admitted on a `research` source's `page` assignment
and on a `web`-kind source, subject to the class rules below. Binding such a profile to any
other kind or capability is `profile-mismatch`. `search` and `answer` retain exact provider
endpoints. The same checks hold a retained response's assigned profile. (The vectors
`endpoint-scope-two-paths-one-origin` and `endpoint-scope-wildcard-two-origins` decide that a
`research` source's `page` assignment admits the member; no vector decides the other rules here.)

**The endpoint form for a constrained page.** This restricts the Gateway's remote-server URL
form (`SPEC.md` §1.2a at `v0.17.0`) to HTTPS names, admitting the empty port as below. It is a
string of at most 2048 ASCII characters, each from U+0021 to U+007E: exactly `https://`, then a
host, then either nothing, `:443`, or `:` followed by nothing, then either nothing or a path,
which begins with `/`. There is no user, query or fragment. The host consists of two or more
dot-separated labels, each of 1 to 63 characters. Each label starts and ends
with an ASCII letter or digit; its other characters are ASCII letters, digits or `-`. The last
label starts with an ASCII letter. There is no trailing dot, underscore, IPv4 or IPv6
literal, wildcard or other port. The path has no `?`, `#` or backslash. Each `%` is followed by
two hexadecimal digits, of either case. The path has no escaped slash or backslash: no `%2f`,
`%2F`, `%5c` or `%5C` anywhere in it. Split the path at each literal `/`. A dot segment is one or
two tokens each of which is `.`, `%2e` or `%2E`. No segment is a dot segment, and no segment's
part before its first `;`, `%3b`, `%3B`, `%3f`, `%3F`, `%23` or `%00`, whichever comes first, is
a dot segment. Thus literal and percent-spelled dot segments are refused, alone or before a path
parameter or an escaped delimiter (`..;x`, `.;`, `%2e%2e;`, `..%3bx` and `.%00` among them),
without decoding any path. Every escape but the four refused above, `%2e` and `%2E` outside a
dot segment included, remains literal bytes and never supplies a segment boundary. This form
holds the receipt's endpoint only when its profile carries `endpointScope`; it changes no
historical receipt rule.
(No vector decides this.)

Each scope entry is either a prefix in that endpoint form, or exactly `https://*`. The wildcard
is admitted only on a profile of class `generated`, which only a research `page` assignment
takes. A `record` profile's scope holds prefix entries only; a `record` profile carrying the
wildcard is `input-malformed`. The wildcard admits every endpoint in that form, including an
origin discovered during a case. It admits neither another scheme nor another port, nor an IP
literal. It asserts no public reachability:
a verifier does not resolve names, check addresses or establish that a host is public. The
Gateway's connection and redirect policy still applies. Neither a source nor a binding document
can narrow the scope per case in this round; `constraints` adds no endpoint rule. A portable
recipe cannot require reads to stay on a case's company origin under a wider installation
profile. Such narrowing needs a later contract. (The vector
`endpoint-scope-wildcard-two-origins` decides the wildcard's admission of two origins; no vector
decides the other rules here.)

**Matching.** Validate the endpoint's form first. An endpoint matches the scope when at least
one entry admits it. For a prefix entry, the hosts are equal, ASCII `A` to `Z` compared as `a`
to `z`; an absent port, `:443` and `:` followed by nothing denote port 443. Compare paths byte
for byte, case and percent spelling included, with no decoding, slash collapse or other
normalization. An absent
prefix path or `/` admits every path, the absent endpoint path included. Otherwise the endpoint
path must equal the prefix path, or start with that path followed by `/`; when the prefix
already ends in `/`, starting with that prefix suffices. Thus `/docs` admits `/docs` and
`/docs/x`, never `/docsx`; `/docs/` admits `/docs/` and `/docs/x`, never `/docs`. No subdomain
match is implied. These comparisons rewrite neither the profile nor the receipt, and require
no URL library. They admit host case and all three spellings of port 443 as the Gateway writes
them today; no new Gateway normal form is required. (The vectors
`endpoint-scope-two-paths-one-origin` and `endpoint-scope-endpoint-outside` decide a path prefix at
a segment boundary, and `endpoint-scope-wildcard-two-origins` decides the wildcard; no vector
decides the other rules here.)

**Admission before acquisition.** A preparer MUST check every requested page URL against the
assigned scope before sending that request. For this check, the URL is of the endpoint form
above, optionally followed by `?` and a query of zero or more U+0021 to U+007E characters other
than `#`, each `%` followed by two hexadecimal digits. The whole URL is at most 2048 bytes.
Remove only the first `?` and everything after it for matching; keep the full request unchanged
for its commitment. An invalid or out-of-scope request fails as `acquisition-invalid`, before
any acquisition for that request. This applies to every discovered URL, not just the first.
Admission holds the requested URL, so a read reached through the Gateway's grounding redirect
(`https://vertexaisearch.cloud.google.com/grounding-api-redirect/…`) needs that endpoint in the
scope, or the wildcard. It is an admission duty, not an offline verifier's reconstruction of
the request URL.
(No vector decides this.)

At binding, a `web` source's literal `url` that cannot meet that request check is
`profile-mismatch`. A `$param` URL is checked when resolved, before acquisition; no case value
is read during profile matching. Research declares no fixed page URL, so a discovered URL
outside the scope is an acquisition failure, not `profile-mismatch`. No model is run to predict
which URLs a recipe could request. These duties add no support for an unread kind: §11 still
refuses it before findings. (The vector `endpoint-scope-endpoint-outside` decides that a discovered
URL outside the scope is an acquisition failure, `acquisition-invalid`, not `profile-mismatch`; no
vector decides the other rules here.)

A profile's `class` is the profile's own; a binding takes it only where the source's kind admits
that class. An `operation`, of any shape §4.1 admits, takes its profile's class, `record` or
`generated`, as do the `http` and `sql` kinds (§4). `local-file` is `asserted` and has no profile
(§4.2). A `selected-file` of provider `google-drive` requires a `drive` input profile of class
`record`; the binding is `record`, and a profile of class `generated` bound to it is
`profile-mismatch` (Runner, "Supported input and trust configuration"). (No vector decides this.)
§4.2 gives each provider's members. The Vectors column of §4's table says which bindings the
staged vectors hold.

For a `research` source, the profile assigned to `answer` serves the model's answer; a profile
assigned to `search` or `page` serves the web reads retained with the answer — the links found,
the pages read — which the record retains as its retained responses (§§4.3, 5.2). Every capability
binding takes `generated`; assigning a profile of class `record` to `answer`, `search` or `page`
is `profile-mismatch`. (No vector decides the refusal: the research vectors bind only
`generated` profiles.)

A `web`-kind source (§4.3) requires a profile of class `record`; the binding is `record`, and a
profile of class `generated` bound to it is `profile-mismatch`. (No vector decides this.)

A profile is the installation's, never the dialect's: a dialect names a profile by its `id` and its
digest, and only an installation supplies one. A verifier is given the profiles it trusts, out of
band, as one JSON array, and MUST NOT take a profile or a key from a preparation, an acquisition or
an export. A source's **profile** is the trusted profile of its `profile` id, whose digest MUST be the
source's `profileDigest`; otherwise, and when a source does not fit its profile — an `operation`
whose request does not fit its profile's shape and adapter (§4.1), under a profile of shape
`command` among them, a tool the profile does not allow, a calculator's profile without
`calculation`, `calculation` without a calculator's profile, a profile bound to an unbound
`operation` of another shape or another record (§4.4) — the finding is `profile-mismatch`.

Each retained response of a `research` source names its own trusted profile by `profile.id` and
`profile.digest` (§4.3). That id MUST be among the profiles given out of band, and its digest MUST
match. The pair MUST be the source's AI assignment or one of its web assignments, with the class
required above; otherwise `profile-mismatch`. The reference in the response supplies neither a
profile nor a key. The source's profile does not substitute for a retained response's profile.

A profile is the installation's classification of a channel. It pins the gateway's key, source,
authority, adapter, shape, endpoint or endpoint scope, class, tools and any research declaration;
it does not pin a credential, a tenant's configuration or a model's weights, and an installation
replaces a profile when a change of those makes its classification wrong (Runner, "Decisions and
ownership").

#### 5.2 Acquisitions

The **acquisitions** are one JSON object with a member for each source acquired, named by the
source's name, of the form `{"response": {"result": R, "receipt": E, "salts": S}}`, exactly, except
for `research` as below and, in format `4.1.0`, a paged source, whose member is `{"pages": [...]}`
as §2.3.4 gives it: the gateway's acquire answer (gateway §6) as the preparer kept it.
`R` is any JSON value; `E` is an object, a version-3 receipt (gateway §1.2a);
`S` is an object of `args` and, optionally, `statement`,
each 64 hexadecimal characters. A source to be acquired that has no member is
`acquisition-missing`; a member for a source that is skipped (§9.2), for a `local-file` source, or
for no source is `acquisition-unexpected`.

A `research` source is the one source whose `response` may lack `receipt` and `salts`: its member
is exactly `{"response": {"result": R}}` when the caller's research record did not come back through
a gateway source, and has the ordinary form above when it did. Both `receipt` and `salts` are
present or both are absent. `R` has §4.3's form. The acquisitions carry exactly the responses `R`
names, by form; a response named in `R.responses` whose `result` is missing gives
`acquisition-missing`, rather than a refusal of the acquisition's form. The order is `R.responses`'s
own; a different order is a different caller assertion, not a finding for disagreement with an
external order. When the record has its own receipt, that receipt also commits `R`'s bytes,
including the array's order, by check 5.

An acquisition is held to its source and its profile, and any of these checks that fails is
`acquisition-invalid`:

1. `E.receiptVersion` is `"3"` and `E.kind` is `"acquisition"`, and each member checks 1–5 or the
   time and session rules below read, except `E.sessionId`, is of the form gateway §1.2a gives it,
   and, beyond gateway §1.2a's forms, `E.servedAt` and `E.acquisition.observedAt` have instants
   (§1).
   `E.callIndex` is an integer (§1) at least zero. `E.sessionId` is a string; this document does
   not hold it to gateway §3a's token form. A member of another type or form makes the receipt
   malformed, `acquisition-invalid`; these form checks precede the time and session rules.
   `E.acquisition` has no member `pageItems`. A receipt with
   `pageItems` attests a page, which no preparation reads, whatever the source's shape, as the
   Runner reads none (Runner, "Deferred scope"). (No vector decides this.)
   A receipt may carry `callRef`, an optional, signed member: the per-call reference a gateway
   sends a binding whose operator opted in (the platform's `callReference`), in the `tools/call`
   request's `params._meta` as `judgment-pack/callRef`, beside the receipt's `sessionId` as
   `judgment-pack/sessionId` (the reference gateway's ADR-0060, from its release `v0.40.0`). No
   check here reads it, so it is held to no form here and changes no answer: check 2's signature
   covers it, as every member it retains, and a receipt with it is read as the same receipt
   without it would be. A gateway verifier of that release holds it to 64 lowercase hexadecimal
   characters; a verifier that does not know the member tolerates it, as gateway §1.2a tolerates
   any signed member it does not know, and the signature still verifies. Two vectors of the
   reference gateway's corpus show it: `corpus/v3/stores/v3-call-ref-valid.json`, a sealed
   session whose receipts carry it, and `corpus/v3/stores/v3-call-ref-absent.json`, the same
   session without it, both `ok`.
2. `E.keyId` is the key identifier of the profile's `publicKey`, and `E.signature`, 128 hexadecimal
   characters, verifies under that key by the equation (§1), over the ASCII bytes
   `judgment-pack-gateway/receipt/3:` followed by the `canon` bytes of `E` with its top-level
   `signature` member removed and every other member retained.
3. `E.source` and `E.authority` are the profile's `source` and `authority`; and
   `E.acquisition.adapter`, `E.acquisition.shape` and `E.acquisition.endpoint` are, as JSON values,
   the profile's `adapter`, `shape` and `endpoint`.
   With `endpointScope` only the endpoint comparison changes: `E.acquisition.endpoint` MUST
   have §5.1's constrained page form and match the scope. The adapter and shape comparisons
   stay exact. Failure, including an endpoint outside that form, is `acquisition-invalid`.
   (The vectors `endpoint-scope-endpoint-outside` and `endpoint-scope-redirect-outside` decide an
   endpoint of that form that the scope does not admit; no vector decides an endpoint outside that
   form or the adapter and shape comparisons.)
4. `E.argumentsCommitment` is `sha256:` followed by the hexadecimal SHA-256 of the 32 bytes `S.args`
   encodes, then the ASCII bytes `args:`, then the `canon` bytes of the source's request (§4.1).
5. `E.resultDigest` is the digest of `R`'s `canon` bytes; an `R` outside the `canon` domain fails.

For each retained response of a `research` source, checks 1–5 apply under that response's trusted
profile, with `E` its `receipt`, `S` its `salts` and `R` its `result`. Check 4 opens the commitment
over that response's own `request`, not the research source's recipe. A failed check is
`acquisition-invalid`. When the research record has its own receipt, checks 1–5 apply to it too,
under the research source's profile and over the source's request and the whole research record.
After the retained responses' checks and before the source's read, the whole record MUST be in
the `canon` domain even when it has no receipt of its own; otherwise `acquisition-invalid`.

**Which URL is held.** For a constrained page, check 3 holds the final URL after followed
redirects, with its query removed, which the Gateway's web adapter writes as
`acquisition.endpoint`. A final redirect target outside the scope fails that check. This does
not check intermediate hops or the requested URL against the scope during replay. The adapter's
retained provenance carries both URLs, but this document does not interpret that result form;
`statement` is a commitment, not a clear URL. Check 4 still commits the full retained `request`,
so changing it without a matching receipt fails. It does not prove the preparer made §5.1's
admission check. No receipt, request, result or salt is relabelled or rewritten for a scope.
(The vector `endpoint-scope-redirect-outside` decides that check 3 holds the final endpoint, and
`endpoint-scope-changed-request` that check 4 commits the retained request; no vector decides the
other rules here.)

Then its times, against the preparation's instant, `verifiedAt`: the instants of
`E.acquisition.observedAt` and `E.servedAt` MUST each be no more than the source's `maxAge`
seconds before `verifiedAt` and no more than 30 seconds after it; otherwise `acquisition-stale`.
That finding names a present instant outside this window only; a time with no instant is
`acquisition-invalid`. (No vector decides this.)
For research, this applies to every retained response and to the record's own receipt when
present, each using the research source's `maxAge`.

Then the sessions. The receipted calls of one preparation are in one of two forms: **they share a
session**, one `sessionId` at `callIndex` values that differ; or **each is alone in a session of its
own and is its session's first call**, each `sessionId` distinct, each `callIndex` 0. One call
alone is in both. Taken in the order of `sources`, the first receipt with which the receipts so far
are in neither form is `acquisition-sessions`. Within a `research` source, every retained
response's receipt participates, in `R.responses` order, followed by the record's own receipt when
present. A record with no receipt adds none of its own. `acquisition-sessions` names only a
well-formed session set that fails this rule; a malformed `callIndex` or `sessionId` is
`acquisition-invalid`. (No vector decides this.)
The form is read from the receipts and from nothing else. In format `4.1.0` the two forms hold over
the receipts of the sources that are not paged; a paged source's session is its own, as §2.3.4
gives it.

An acquisition's **citation** is `{"callIndex", "sessionId", "signature"}`, those three members of
its receipt.

These checks are receipt-only. They do not establish that a session is sealed or complete, that no
attempt was left out, or that a caller did not choose among valid answers, in one session or in two
(Runner, "Time, sessions, errors and retries"). The receipt's `caller`, its `statement` and its
`witness` are the gateway's verifier's to read (gateway §1.4, §4), and are not read here. Its chain
(`prevSignature`) is read for a paged source's pages alone: check 1 holds it to its form, `null` or
a signature, and to `null` exactly when the receipt's own `callIndex` is `0`; the paged session
rule holds each later page's to the `signature` of the page before (§2.3.4). For every other
acquisition it is not read here.

### 6. Reads

A **read** turns the **value read** into a **claim**, an object of exactly `facts`,
`evidenceAvailability`, `acquisitionStatus`, `reason` and `basis`. A source's `read` is an object of
`unwrap`, optional, and exactly one of `copy` and `rule`. The case's read is
`{"copy": {"facts": F, "evidence": V}}`, `F` and `V` the case's `facts` and `evidence`; in format
`4.0.0`, a case with a rule has the read `{"copy": {"facts": F, "evidence": V}, "rule": R}` (§2.2.1).
For research only, §6.4 also admits the form `{"sources": [S, ...], "rule": R}`.

The **read digest** of a source is the digest of its `read`'s `canon` bytes, as the dialect writes
it; the case's is the digest of the case's read, so built.

#### 6.1 The value read

The value read starts as the acquisition's result, `R`, and for the case as the case document.
`unwrap` is an array of one to four pointers, applied in order: each MUST resolve, in the current
value, to a string that holds exactly one JSON value, read as §1 reads a document, which becomes the
current value; otherwise `read-failed`. An unwrap is not a count of records: a read that needs one
record guards it. An unwrapped value may hold numbers that are not integers, which a rule may
compare (§6.3) and no claim may carry.

For a source whose profile is a calculator's, the value read is held to §7 before the read applies.

#### 6.2 Copy

`copy` is an object of exactly `facts`, an array of `{"target": P, "source": Q}`, and `evidence`, an
array of `{"requirement": I, "source": Q}`, each entry exactly those members; both arrays are
REQUIRED, as the Runner requires them, and either may be empty. `P` is a fact target (§8.1), `I` a
non-empty string, `Q` a pointer. A copy names each requirement at most once, and one that names a
requirement twice is refused with the dialect. (No vector decides this.) The claim:

- `facts` starts as `{}`; for each entry whose `Q` resolves in the value read, that value is written
  at `P` (§8.1). An entry whose `Q` does not resolve writes nothing. (No vector decides this.)
- `evidenceAvailability` gives, for each entry whose `Q` resolves, `I` the value there, which MUST be
  `present`, `absent` or `unknown`, or the read fails, `read-failed`. An entry whose `Q` does not
  resolve gives `I` nothing. (No vector decides this.)
- `acquisitionStatus` is `resolved`, and `reason` is `copied`.
- `basis` is every entry's `Q`, of `facts` and of `evidence`, distinct, ordered by code point.

A value a copy writes MUST be in the `canon` domain, its numbers integers; otherwise `read-failed`.

#### 6.2a Target conversion, reconciliation and quality

The dialect owns data quality. A fact entry in a copy may keep §6.2's exact two-member form, or it
is a closed **quality target** with `target`, `type`, `required`, and exactly one of `source` or
`observations`; it may also have `convert` and `domain`. `type` is `string`, `decimal`, `boolean`
or `date`. `required` is a boolean. A quality target with `source` names one pointer. With
`observations`, it names two to 16 closed `{"id", "source"}` objects, their non-empty ids distinct,
and has `reconcile`. This remains one target owned by one read: §8.1's target-overlap rule is
unchanged.

`convert` is one of these closed deterministic rules, applied independently to every present
observation before reconciliation:

| Kind | Other rule members | Result |
| --- | --- | --- |
| `decimal-from-text` | `decimalSeparator`, `.` or `,`; `thousandsSeparator`, empty or the other one of `.` and `,`; `sign`, `none`, `minus` or `plus-minus`; `whitespace`, `reject` or `trim` | a Core §2.2 decimal string |
| `decimal-from-number` | none | the JSON number literal rendered without an exponent as the mathematically equal Core §2.2 decimal string |
| `boolean-from-text` | non-empty, disjoint `true` and `false` spelling arrays, each of at most 16 distinct strings | the corresponding JSON boolean |
| `trim` | none | the string without leading or trailing Unicode whitespace |
| `collapse-whitespace` | none | the trimmed string with each non-empty run of Unicode whitespace replaced by U+0020 |
| `date-from-text` | `format`, one of `YYYY-MM-DD`, `MM/DD/YYYY`, `DD/MM/YYYY` | the existing calendar date as `YYYY-MM-DD` |

Here whitespace is exactly U+0009–U+000D, U+0020, U+0085, U+00A0, U+1680,
U+2000–U+200A, U+2028, U+2029, U+202F, U+205F and U+3000; no host-language
whitespace class extends that set.

For `decimal-from-number`, split the JSON literal into sign, integer digits, fraction digits and
base-ten exponent. Concatenate the integer and fraction digits, move the decimal point from after
the original integer digits by the signed exponent, inserting zeroes on the side crossed. Strip
leading zeroes from the resulting integer part, retaining one, and trailing zeroes from the
fraction; omit an empty fraction. A zero result is exactly `0`, including for every negative-zero
literal. No binary floating-point operation participates.

For `decimal-from-text`, after the declared whitespace and sign rules, the integer part is either
ungrouped `0` or `[1-9][0-9]*`, or `[1-9][0-9]{0,2}` followed by one or more groups each exactly
the non-empty `thousandsSeparator` and three ASCII digits. The optional decimal part is exactly
`decimalSeparator` followed by one or more ASCII digits. The separator occurs nowhere else;
therefore `1,,2`, misplaced groups and separators in the fraction are `not-a-number`.
`date-from-text` checks the declared lexical form before the calendar date: four, two and two
ASCII digits in the positions of `YYYY-MM-DD`, and exactly two, two and four in those of
`MM/DD/YYYY` or `DD/MM/YYYY`. A width mismatch is `invalid-encoding` even when a host parser would
accept it.

No other kind is admitted; an operation outside this table is upstream preparation, not a dialect
conversion. Missing stays missing. A conversion carries `null` unchanged to the type check; since
`null` is outside every quality `type`, it records `wrong-type` and yields no fact. A rule applied
to another JSON type or an invalid date has failure `invalid-encoding`; a decimal input that does
not name a number has `not-a-number`; a boolean spelling outside both lists has `out-of-domain`.
A failed conversion
produces no candidate and never a coerced value.

`reconcile` is exactly `{"mode": M}` for `agree` and `first-present`, or
`{"mode":"precedence","precedence":[I,...]}`. `precedence` lists every observation id exactly
once in its chosen order; the first present converted candidate in that list wins.
`first-present` uses observation declaration order. `agree` yields the common JSON-equal value when
all present candidates agree and otherwise records `conflict` and yields no value. An absent
candidate is not a conflicting value. `last-writer-wins` is not a mode and is `input-malformed`.
The reconciliation lineage records the mode, every present observation id, and the chosen id,
agreement or conflict as applicable.

`domain` is exactly `{"in":[V,...]}`, one to 64 values in the `canon` domain, or
`{"decimalRange":{"min":D,"max":D}}`, inclusive, both endpoints Core §2.2 decimal strings and
the minimum no greater than the maximum. After conversion and reconciliation, a missing required
value records `missing-required`; a value not of `type` records `wrong-type`; a value outside
`domain` records `out-of-domain`. These are closed quality findings, as is `conflict`. Their target
is omitted from the facts document: to the pack it is an unknown fact, and the pack's `onUnknown`,
not the dialect, decides the consequence. Zero, `false` and the empty string are present. A `null`
candidate is present input but outside all four declared types: it records `wrong-type`, is omitted
from the facts document and is never silently repaired.

For every quality target, its lineage entry has `transformation`, exactly `applications` and
`findings`, and `reconciliation` when declared. Each application records its observation `id`,
pointer `source`, state `missing`, `present` or `failed`, the literal-preserving preparation-form
JSON text of the source value when present (with the acquisition retaining its source bytes),
the conversion `rule` when one applies, and exactly the `result` or closed `failure` code. Thus the
preparation records every application, successful or failed. The declaration, including every
rule, observation order, domain and reconciliation choice, is already in the read digest and the
dialect digest. No product may convert a value on the way to a pack outside this declared read.

#### 6.3 Rule

`rule` is a **derivation rule**, version 1: the portable derivation rule the Runner vendors, cited in
the Status, restated here whole. In format `4.0.0` a rule MAY also be of version `2.0.0` (§2.2.4),
which this section does not describe.

A rule is an object of exactly `ruleVersion`, the string `"1"`; `parameters`, an object mapping each
parameter the rule reads to its type; and `clauses`, an array of one to 64 clauses, the last of
which has the `when` `{"op": "always"}`. Each parameter a rule declares MUST be in the source's scope
with the type declared, and its value is the scope's. A clause is an object of exactly `when`, a
condition; `claim`, a claim form; and `reason`, a string.

A condition is one of the objects below, each of exactly the members shown; `P` is a pointer into
the value read, and `N` and `M` name parameters the rule declares.

| Condition | True when |
| --- | --- |
| `{"op": "always"}` | always |
| `{"op": "exists", "field": P}` | `P` resolves |
| `{"op": "equals", "field": P, "to": X}` | `P` resolves to a value JSON-equal to the literal `X` |
| `{"op": "equalsParam", "field": P, "param": N}` | `P` resolves to a value JSON-equal to `N`'s value |
| `{"op": "isTrue", "field": P}` | `P` resolves to `true` |
| `{"op": "isDecimalString", "field": P}` | `P` resolves to a string that is `0`, or a digit other than `0` followed by any digits |
| `{"op": "freshWithin", "field": P, "asOf": N, "maxAge": M}` | `P` resolves to a string with an instant, `N`, of type `timestamp`, has an instant, and `0 ≤ instant(N) − instant(P) ≤` the value of `M`, of type `integer`, in seconds |
| `{"op": "all", "of": [C, …]}` | every condition listed is true, which the empty list is; evaluated in order, stopping at the first that is false |
| `{"op": "any", "of": [C, …]}` | some condition listed is true, which the empty list is not; evaluated in order, stopping at the first that is true |
| `{"op": "not", "of": C}` | `C` is false |

`all` and `any` list at most 64 conditions. **JSON-equal** compares type and value: numbers by their
mathematical value, so that `1` and `1.0` are equal; strings, booleans and `null` by value; arrays
element by element, in order; objects as sets of members. A number and a string are never equal.

That `N` and `M` name parameters the rule declares is a `freshWithin`'s form; their types are part of
its truth. A `freshWithin` whose `asOf` names a declared parameter of a type other than `timestamp`,
or whose `maxAge` names one of a type other than `integer`, is false, and the dialect is not
malformed.

A claim form is an object of exactly `facts`, an array of `{"pointer": P, "from": Q}`, each exactly
those members, `P` a fact target and `Q` a pointer into the value read; `evidence`, an object mapping
requirement ids to `present`, `absent` or `unknown`; and `acquisitionStatus`, one of `resolved`,
`absent` and `unknown`. A **requirement id**, in a claim form as in a copy (§6.2), is a non-empty
string, and that unqualified form is its only form.

**Deriving the claim.** The **match** is the first clause whose `when` is true; the last clause
ensures there is one. A **leaf** is a condition other than `always`, `all`, `any` and `not`, and
each leaf that is evaluated looks up its `field`. The claim is:

- `facts`: `{}`, and for each entry of the match's `facts`, in order, the value at `Q` in the value
  read written at `P` (§8.1); a `Q` that does not resolve fails the read, `read-failed`, and so does
  a value outside the `canon` domain;
- `evidenceAvailability`: the match's `evidence`;
- `acquisitionStatus`: the match's `acquisitionStatus`;
- `reason`: the match's `reason`;
- `basis`: the `field` of every leaf evaluated while the `when` of each clause up to and including
  the match was evaluated, distinct, ordered by code point. A leaf after a stop in `all` or `any` is
  not evaluated, and adds nothing.

A rule not of this form — a member, a condition or a claim form outside it, an unknown `op`, a type
other than the three, a literal outside the `canon` domain, a last clause that is not `always` — is
refused with the dialect (§11).

#### 6.4 Reconciliation of research sources

Section 8.1 still says: "No fact target of one source may equal another, or be a prefix of another
by whole tokens, of the same source or another, the case included". Overlapping fact targets are
`input-malformed`; last-writer-wins is not a reading of that text. A field name within a research
record is not a fact target: several sources may observe the same logical field, while only one
read writes the pack's target for it.

The one additional read form is `{"sources": [S, ...], "rule": R}`, exactly those two members,
on a version-3 `research` source. `sources` is an ordered array of 1 to 15 distinct names of
earlier `research` sources in the dialect; `R` is exactly the version-1 rule of §6.3. No `copy`
or `unwrap` is present. A missing, repeated, current, later or non-research source name, use on
another kind or version, or an extra member is `input-malformed`; a count over 15 is
`input-over-bound`. This dependency reads results, not source parameters, and adds no parameter
type or implicit fact target. Unavailable parameter values still skip their own source (§3).

The value read is the closed object `{"current": C, "sources": U}`. `C` is this source's `R`;
`U` is an object whose keys are the declared earlier names, each holding that source's retained
`R` after its acquisition checks. A skipped source's key is absent; no `null` or invented
`not-found` entry fills it. No other source is visible. A needed acquisition that is missing or
fails §5.2 ends preparation with that finding; fallback never catches invalid receipts or
`acquisition-stale`. Both acquired and skipped inputs count toward the declared source bound.
The derived value is held to §12's nesting bound before the rule applies, `input-over-bound`
otherwise; references do not duplicate input bytes in the combined document-size bound.

In a condition, the pointer list is closed: `/sources/<source>/fields/<field>` or
`/current/fields/<field>`, and either pointer followed by `/status`, `/value` or `/values`,
or a descendant of either pointer's `/value` or `/values`, each name escaped as one token.
Here `<source>` is a name the read's `sources` lists and `<field>` a field that source declares;
for `/current`, it is a field this source declares. An unlisted source, an undeclared field or
any other pointer in a condition is `input-malformed`.
Conditions and claim forms keep §6.3's semantics; the first matching clause is the declared
precedence.
The rule MUST explicitly test a `found` status before selecting a value and name in its clauses
what absence, `not-found`, `stale` and `conflicting` do: advance to another source, or produce
an `absent` or `unknown` claim with no value for that target. The admissible fact `from` set is
closed: `/sources/<source>/fields/<field>/value`, `/current/fields/<field>/value`, or a descendant
of either. Any other `from`, including one under `values`, is `input-malformed`. Each selected
field MUST be declared by the source it names; otherwise `input-malformed`.

Let `<entry>` be that field entry's pointer, `/sources/<source>/fields/<field>` or
`/current/fields/<field>`. Its status guard is exactly
`{"op":"equals","field":"<entry>/status","to":S}`. The selecting clause's condition is that
guard with `S` equal to `"found"`, or an `all` with that guard as a direct member. Every selected
field also has that exact guard for each of `"not-found"`, `"stale"` and `"conflicting"`, and
the exact absence guard `{"op":"not","of":{"op":"exists","field":"<entry>"}}`.
These other-status and absence guards count anywhere in any clause's condition, at any depth
and polarity, whether or not evaluation reaches them. Missing guards are `input-malformed`.
In this version a reconciliation claim writes fact targets only: every claim form's `evidence`
MUST be `{}`, otherwise `input-malformed`. The last `always` clause has no facts and status
`unknown` or `absent`.
`all`, `any` and `not` combine the guards using §6.3; no new rule operator is added.

For example, a rule on `secondary`, with `sources: ["primary"]`, first guards primary's field
as `found` and copies its `value`. A second clause guards primary as absent, `not-found` or
`stale`, and secondary as `found`, then copies secondary's value. A third guards either as
`conflicting` and yields `unknown` with no fact. A fourth guards secondary as absent,
`not-found` or `stale` and yields `unknown` with no fact. The final `always` clause yields
`unknown` with no fact. The missing-entry guards are `not` of `exists` on each field entry.
The first clause therefore wins even if secondary conflicts; that order is part of this
example's declared policy. Authors may choose another order, but must write it in the rule.
Each clause's `reason` states its choice. A missing `from` pointer in a matched claim remains
`read-failed`, not permission to try the next clause. Non-found answers do not invent defaults.

The source list and whole rule enter the read digest and the dialect digest, in their written
order. The rule's `basis` and lineage's `candidateFrom` use the pointers into the combined value.
The target belongs to this source alone, of class `generated`, with generated influence; it
must admit `generated` (§8.2). The earlier sources retain their own outcomes and receipt lists;
§9.1's citations and §9.3's `receipts` are unchanged, and are not duplicated into the later
source's list. A rule reading several results establishes only the declared derivation from
those checked bytes (§13). (No vector decides this.)

### 7. Calculated values

An installation declares a calculator on an input profile, as `calculator` (§5.1). Declaring it,
the installation asserts that each tool the profile allows computes a deterministic function of the
inputs it echoes and the tables it reports, and calls no model. Nothing here can check that. A
calculator that calls a model is not a calculator: its profile is `generated`.

A source whose profile is a calculator's declares `calculation`, an object of exactly `inputs`, an
object mapping each input name to the name of a parameter in the source's scope, never `runAt`; and
`tables`, an object mapping each table name to an integer from 1 to 315360000, the most seconds its
contents may be old.

The value read MUST be an object whose member `calculation` is an object of exactly `calculator`, an
object of exactly `name` and `version`; `status`, one of `computed`, `input-missing` and
`cannot-compute`; `inputs`, an object giving each input the calculator used, by name, with its
value; and `asOf`, an object giving each table it read, by name, with a timestamp. That answer is
held to the source, and any of these checks that fails is `calculation-invalid`:

- `calculator` is the profile's `calculator`;
- every input it echoes is bound in `calculation.inputs`, and its value has the same `canon` bytes
  as the value of the parameter it is bound to: `"7"` is not `7`;
- every table it reports is named in `calculation.tables`, with a timestamp that has an instant;
- when `status` is `computed`, every input bound is echoed, and every table named is reported, as of
  no more than its limit before `verifiedAt` and no more than 30 seconds after it.

When `status` is `computed`, the source's read applies to the value read. Otherwise it does not
apply, and the claim is: `facts` `{}`; `evidenceAvailability` giving `unknown` to each evidence
target of the source (§8); `acquisitionStatus` `unknown`; `reason` `calculation-input-missing` or
`calculation-cannot-compute`; and `basis` `["/calculation/status"]`. A calculator that could not
compute has answered about the case; a stale table, or an answer about other inputs, is a fault of
the source, and fails the preparation.

Each lineage entry of a calculated source that was acquired carries `calculation` (§9.3), an object
of: `calculator`, `status` and `asOf`, as answered; and `inputs`, an array with one object for each
input echoed, ordered by the input's name, of exactly `name`, the input; `parameter`, the parameter
it is bound to; and `source` and `pointer`, where that parameter's value came from: `"case"` and its
case pointer, or the earlier source's name and its fact pointer. The values echoed are not repeated:
the acquisition holds them.

### 8. Targets, classes and admission

The **targets** of a source are its fact targets and its evidence targets, fixed by the dialect and
not by what an acquisition returns: for a copy, its entries' `target` pointers and `requirement`
ids; for a rule, every pointer of every claim form's `facts`, and every requirement of every claim
form's `evidence`, over all clauses. Every target is recorded in the lineage (§9.3), with a value or
without.

#### 8.1 Facts and evidence

A **fact target** is a pointer other than the empty string. Writing a value at it in a document
creates each object on the way, every token naming an object member. No fact target of one source
may equal another, or be a prefix of another by whole tokens, of the same source or another, the
case included; no requirement may be an evidence target of two sources; and there are at most 256
fact targets and 128 evidence targets in all. A dialect that breaks one of these is refused.

A preparation's **facts document** is `{}` with, for each outcome in order (§9.2) and each fact
target its claim gives a value, that value written at the target. Its **evidence-availability
document** is an object giving, for each outcome in order, each requirement its claim's
`evidenceAvailability` names, that value, `unknown` included. (No vector decides that `unknown` is
written rather than left out.) They are the facts document and the evidence-availability document
an evaluation takes (Core §8.2), and those its record carries (§11).

#### 8.2 Classes and admission

A target's **class** is its source's: `asserted` for the case and a local file; for every other
source, the binding's class under §5.1's rule for its kind. `record` names the acquisition channel,
a signed read of a system, and not the authorship or truth of every byte the system holds;
`generated` names a model's answer.

A source's **generated influence** is true when its class is `generated`, or when a source parameter
it declares comes from a source whose generated influence is true; each of its targets carries it.
A dependency so cannot erase a model's influence. (The research vectors hold generated sources and
no source parameter, so no vector decides this.)

Each target **admits** `asserted` and `record` by default. `admits`, an object of `facts`, mapping
fact targets to arrays of classes, and `evidence`, mapping requirements to arrays of classes, both
optional, replaces the list of each target it names. A target is admitted when its class is in its
list and, when its generated influence is true, so is `generated`. Every target is held to it, one no
acquisition reached included; a target not admitted is `admission-refused`. A target named in
`admits` that no source writes is refused with the dialect.

### 9. The preparation

#### 9.1 Members

A preparation is a JSON object of exactly:

| Member | Form | Meaning |
| --- | --- | --- |
| `version` | the integer `2`, or `3` | the preparation format: the legacy dialect's integer `version`, or the family selected by a named dialect's `formatVersion` (§2.1); never its artifact `version`. A preparation of a dialect of format `4.0.0` or `4.1.0` has `formatVersion`, `"4.0.0"` or `"4.1.0"`, in its place (§2.2.6, §2.3.8) |
| `verifiedAt` | a timestamp | the instant: the one every freshness check is held to, and the value of `runAt` |
| `mappingDigest` | a digest | the dialect digest (§2) |
| `verification` | the string `verified acquisitions; session sealing and input truth are not established` | the preparer's account of its checks, the same in every preparation of this version |
| `cites` | an array | every acquisition's citations (§5.2), in the order below |
| `lineage` | an array | §9.3 |
| `outcomes` | an array | §9.2 |

In versions 2 and 3 alike, `cites` is ordered by `callIndex`, those of one index in the order of
`sources`, as the reference Runner writes it: each acquired source adds its one citation, and the
case, a local file and a skipped source contribute none. A `research` source has a rule of its own,
which no vector tells apart from that one: in a preparation with one, `cites` is in the order of
`sources` instead, the `research` source adding every retained response's citation in
`R.responses` order, followed by the record's own citation when it has one, and every other
acquired source its one citation. The research list is also its lineage entries' `receipts`
(§9.3). (No vector decides the rule of `research`.) In format `4.1.0`, in a preparation of a dialect
that declares a paged source, acquired or skipped, `cites` is in the order of `sources`: each
acquired paged source adds its pages' citations in call order, a `research` source its list as
above, and every other acquired source its one citation (§2.3.8).

#### 9.2 Outcomes

There is one outcome for the case, first, and one for each source, in the order of `sources`. A
source is **skipped** when a source parameter it declares has no value (§3): it is not acquired and
its read does not apply. An outcome is an object of:

- `name`: `case`, or the source's name;
- `parameters`: an object giving each parameter of the scope (§3), `runAt` included, its value, with
  the literal the case or the earlier source wrote; for a skipped source, those that have a value;
- `arguments`: the source's request (§4.1), for a source acquired, and absent otherwise;
- `claim`: the claim (§§6–7); for a skipped source, the object of exactly `acquisitionStatus`
  `"unknown"`, `basis` `[]`, `evidenceAvailability` `{}`, `facts` `{}` and `reason`
  `"dependency-unavailable"`, giving no fact and no availability;
- `status`: the claim's `acquisitionStatus`, so `unknown` for a skipped source;
- `reason`: the claim's `reason`, so `dependency-unavailable` for a skipped source;
- `rule`: in format `4.0.0`, for the case when it has a rule, that rule's claim, status and reason
  (§2.2.6); absent otherwise;
- `paging`: in format `4.1.0`, for an acquired paged source, the loop's end, the number of pages and
  the next references followed (§2.3.8); absent otherwise.

The vector `skipped-source-dependency-unavailable` holds this form.

#### 9.3 Lineage

There is one lineage entry for each target of the case and of each source, in the order of the
outcomes; within one outcome, its fact targets ordered by code point, then its evidence targets
ordered by code point. (No vector decides facts before evidence.) An entry is an object of:

| Member | Value |
| --- | --- |
| `source` | the outcome's `name` |
| `kind` | `fact` or `evidence` |
| `target` | the fact target or the requirement |
| `class` | the target's class (§8.2) |
| `generatedInfluence` | its generated influence |
| `present` | `true` when the claim gives the target a value — a value at the pointer, or any availability for the requirement — and `false` otherwise |
| `status`, `reason` | the outcome's |
| `basis` | the claim's `basis`, or `[]` for a skipped source |
| `dependencies` | the source's declared source parameters, as below, for every source that declares one, acquired or skipped; absent for the case and a source that declares none |
| `candidateFrom` | the pointers of the value read that the dialect could copy to the target, distinct, ordered by code point: a copy entry's `source`, or each `from` of a claim form that writes the target; absent when there is none, as for a rule's evidence target |
| `readDigest` | the read digest (§6) |
| `receipt` | the acquisition's citation; for `research`, the record's own citation when it has one; absent for the case, a local file, a skipped source, a research record with no receipt of its own and, in format `4.1.0`, an acquired paged source (§2.3.8) |
| `receipts` | added in version 3: for an acquired `research` source, the same ordered list of citations it adds to `cites` (§9.1), including the record's own when present; in format `4.1.0`, for an acquired paged source, its pages' citations in call order, the list it adds to `cites` (§2.3.8); absent otherwise |
| `calculation` | §7, for a calculated source that was acquired; absent otherwise |
| `derivation` | added in format `4.0.0`: for a target of a rule of version `2.0.0`, how the match wrote it (§2.2.6); absent otherwise |

`candidateFrom` lists what the dialect could read into a target, and not what was read; `basis`
lists what was read to decide.

`dependencies` is present on every target entry of a source that declares a source parameter,
acquired or skipped. It is an array of every source parameter the source declares (§3),
including those that have a value, ordered by `parameter` by code point. Each element is an
object of exactly `parameter`, the parameter's name; `source`, the earlier source's name; and
`pointer`, the fact target read. In
`skipped-source-dependency-unavailable`, both `approver` from `sponsor` and `requestType` from
`intake` appear, in that order, though `requestType` has a value and `intake` is the first source.
An acquired source whose parameters all have values carries them too, including one whose
claim is `unknown`.

#### 9.4 What derives a preparation

A preparation holds the instant, the dialect's digest, each scope's values, each request, each
claim and each acquisition's citation. It does not hold the case, the results or the receipts, which
a verifier is given (§11). What derives a preparation is the dialect, the case, the acquisitions,
the profiles and the instant, and nothing else.

#### 9.5 The canonical form of a preparation

A preparation's digest is taken of all of it in this form, the form the Runner digests a
preparation in (Runner, "The canonical form of a preparation"):

- **Members**: each object's members ordered by name, comparing the names' UTF-8 bytes, which orders
  them by code point; an array keeps its order.
- **Whitespace**: none between tokens.
- **Numbers**: the literal, its characters kept. Every number of a preparation is an integer (§1):
  `-0` stays `-0`, and `9007199254740991` and `-9007199254740991` are written whole, without an
  exponent.
- **Strings**: `"` and `\` are written `\"` and `\\`; U+0008, U+0009, U+000A, U+000C and U+000D are
  written `\b`, `\t`, `\n`, `\f` and `\r`; every other code point below U+0020 is written `\u00`
  and two hexadecimal digits; `&`, `<` and `>` are written `\u0026`, `\u003c` and `\u003e`, and
  U+2028 and U+2029 are written `\u2028` and `\u2029`; every other code point is written as its
  UTF-8 bytes, `/`, U+007F and every character outside ASCII included. `A&B <x> café ☃` is written
  `A\u0026B \u003cx\u003e café ☃`.
- **`true`, `false` and `null`** as they are.
- **`verifiedAt`** is 20 characters, and each outcome's `parameters` gives `runAt` the same string.
  A preparation recomputed at another instant is another preparation, with another digest.

This is not `canon`, which writes `&`, `<` and `>` as they are and `-0` as `0`. A dialect's, a
profile's, a read's and a result's digests, and the bytes a receipt's signature covers, are
`canon`'s.

The preparation's **digest** is the digest of those bytes, and its **binding** is these bytes
exactly, the digest in place of `D`:

```text
{"kind":"judgment-pack-runner/preparation/1","digest":"D"}
```

`kind` then `digest`, with no whitespace: the member a runtime's evaluation record carries as its
caller gave it (runtime ADR-0050). The scheme names the Runner because the Runner defined it; every
binding recorded names it, and this document keeps it unchanged.

### 10. The output side

A dialect's output side says how a disposition becomes the arguments of a write. An **output
dialect**, version 1, is a JSON object of exactly `outputVersion`, the string `"1"`; `platform`, a
non-empty string naming the catalog platform whose write tools it holds, as the gateway's engine
configuration names one; and `policies`, an object mapping each write tool's name to a **decision
policy** in the form the gateway's engine configuration gives an entry of a platform's
`decisionPolicy` (the gateway's `docs/design/engine-config.md` at `v0.15.0`, the release the Status
names, and gateway §1.2a, `policy`): `outcomes`, the outcome ids a record must have decided; optionally `packs`,
`reviewed` and `requireSignedRecord`; `bind`, pairs of a pointer into the write's arguments and a
pointer into the record's `inputs.facts`, whose values must be equal; `fix`, pairs of a pointer into
the arguments and the value the argument there must be; and `closed`, whether every argument must be
reached by `bind` or `fix`. This document restates none of it: the gateway's form is the output
side's.

A policy's digest is the digest of its `canon` bytes, which is the `policy` an action receipt
carries for a write held to it (gateway §1.2a); an output dialect is digested so too. The input
side and the output side are two documents, each with its own digest, so that a version-2 dialect
document stays the Runner's mapping v2 document byte for byte.

A policy holds a write to its decision record at the moment of the gateway's check: by `bind`, an
argument to a fact the record evaluated; by `fix`, an argument to a value the policy fixes; and, by
`closed`, the arguments to exactly those named. What that establishes is the gateway's (gateway
§1.2a, "What `decision` establishes"): not that the target read the arguments as intended, not that
the target was unchanged since the record, and not that a person approved the write.

An action receipt may carry three more members, each optional and each signed with every other
member (gateway §1.2a; the reference gateway's ADR-0054, from its release `v0.39.0`, and ADR-0063,
from `v0.41.0`). A receipt without them verifies as it did before. A verifier that does not know
them tolerates them, and checks none of their forms.

- **`action.approvals`** cites the approval records the requester relied on: 1 to 8 entries, each
  exactly `{kind, id, digest}`, no `id` given twice. `kind` is `"single"`, a record that approves
  this one action, or `"standing"`, a record that authorizes writes of a class over time. `id` is
  the record's own identifier, in the form of a scope identifier. `digest` is `"sha256:"` and 64
  lowercase hexadecimal characters over the record's exact bytes. The record's format is neither
  this document's nor the gateway's. A verifier checks the form of a citation and reads no record.
  A citation's `id` is in the clear in the receipt, so a system should mint opaque ones, and its
  `digest` is unsalted, so a record of little entropy can be guessed from it.
- **`action.approvalsResolved`** is the value `true`, and only beside `approvals`. The signing
  gateway signs it when it found each cited record before the write was sent, as below. A verifier
  resolves nothing again.
- **`scope`**, at the top level and with its `scopeSalt`, names the scope identifier the operator
  fixed on the write source, as an acquisition's does. The session's seal holds an action's scope
  as it holds an acquisition's (`seal-scope-mismatch`). A read-back resolves its action only where
  both carry the same scope or neither carries one (`action-reconciliation-unresolved`). The
  gateway refuses, before anything is sent, a scoped action that cites a receipt of another scope
  or of none. A verifier resolves a citation by its three strings alone (gateway §4 step 5) and
  does not compare its scope.

**What a citation shows.** A citation is the requester's claim. It shows that the requester named
these records, by kind, id and digest, before the write was sent. It never shows that a record
exists, says what it is claimed to say, was made by anyone in particular, covered this scope or
this write, or was in force when the write was sent. `approvalsResolved` adds only this: before
the write, the signing gateway found a regular file at `<kind>/<id>` under its approval-record
directory for the action's scope, its own directory for an action of no scope, whose bytes hash to
each cited digest. It does not say that the file is there now, what the record says, or who made
it. A receipt without `approvalsResolved` says nothing either way. None of these members says that
a person approved the write.

A **dry-run receipt** (gateway §1.2c) is the gateway's signed word that a write would have passed
its checks, with nothing sent. It is signed under a prefix of its own,
`judgment-pack-gateway/dry-run/1:`, and is in no session. It has exactly these members:
`dryRunVersion`, the string `"1"`; `authority`, `keyId`, `servedAt` and `signature`, as a
receipt's; `source`, `<platform>/write`; and `action`. It may also carry `alg`, as a receipt does;
`scope`, exactly when the write source is fixed to a scope identifier; and `delegation`, exactly
under a delegation, in gateway §11.7's form. Its `action` has exactly `requester`, `decision`,
`cites`, `tool` and `request`, and may also carry `policy`, `approvals` and `approvalsResolved`.
It has no `receiptVersion`, `kind`, `sessionId`, `callIndex`, `prevSignature`, `resultDigest`,
`argumentsCommitment`, `witness`, `scopeSalt` or `artifact`, and its action has no `adapter`,
`observedAt` or `delivery`, since no target answered. Every receipt verifier finds it `malformed`.
The members of an action receipt signed under its prefix are `signature-mismatch` as a receipt. So
no verifier accepts a dry-run as an action. A dry-run verifier holds a dry-run receipt to its own
form, prefix and pinned key: a member missing, out of its form or not named above, `receiptVersion`
and `kind` among them, is `malformed`; a `keyId` or an `alg` that is not the pinned key's is
`key-mismatch`; and a signature under another prefix is `signature-mismatch`.

Any of these members out of its form is `malformed` (gateway §1.4, order 1).

No preparation reads the output side, and no conformance class of this document reads it. The
vectors of the action receipt members above and of the dry-run receipt are staged in
`conformance/action-receipt/`, in no corpus, and its README gives each one's expected verdict. The
rest of the output side has no vectors yet.

### 11. Verifying a preparation

A preparation verifier is given:

- the dialect document; the case document; the acquisitions (§5.2), `{}` when there are none; the
  input profiles it trusts (§5.1); and, for a dialect with an unbound source, its binding document
  (§4.4);
- the **preparation** to verify;
- optionally, the **record**: the line of bytes, without its newline, of the runtime evaluation
  record whose binding it holds to the preparation. A Runner export of version 2 carries the record
  as the member `run.audit` of its `run.json`, and not its bytes: the line taken from such an export
  is that member's value exactly as `run.json` writes it, with no re-encoding; and
- whether it **requires a binding**.

**Replaying research.** For a `research` source (§4.3), the verifier replays the source's read over
the caller-assembled research record `R`, carried as `response.result`, at the given preparation's
`verifiedAt`. `R.responses` retains the AI connection's answers and the web reads retained with it.
Before the read applies to `R`, each retained response is checked under its own trusted profile,
over its own request and result, with §5.2's checks 1–5, times and sessions; the record's own
receipt, when present, is checked too. The findings below run per source and, within it, per
response in `R.responses` order, then for the record's own receipt when present. The recipe's
`question`, `constraints`, `model`, `evidence`, `fields` and `capabilities` are recorded in the
dialect and under its digest. The model and required capabilities are held to the trusted
profiles then bound (§4.4, §5.1), not to the model's actual execution. The recipe is never
re-executed: verification calls neither the model nor the web. No model output is produced
or compared. For §6.4's read, the same checked record and the declared earlier results form the
combined value; those earlier acquisitions have already passed their own checks. A replay
establishes only what §13 says a derivation and an acquisition establish. (No vector decides this.)

**A research fixture.** In the terms of the staging README
([`conformance/dialect/README.md`](https://github.com/Judgment-Pack/judgment-pack-spec/blob/main/conformance/dialect/README.md)),
one fixture is a directory holding:

| File | Given to the verifier as |
| --- | --- |
| `mapping.json` | the bound dialect, with the research recipe and its read (§4.4) |
| `unbound.json` | beside it, the published dialect with unbound research sources |
| `binding.json` | beside it, the binding document used to make `mapping.json` |
| `case.json` | the case document, including the recipe's case parameters |
| `sources.json` | the acquisitions: each `R`, including `R.fields` and `R.responses` (§4.3, §5.2) |
| `profiles.json` | every assigned AI and web profile, including assignments no response uses |
| `run.json` | the preparation, `run.input.preparation`, and the evaluation record: the bytes `run.auditBytes` holds in standard base64, or, in an export of version 2, `run.audit` exactly as `run.json` writes it, with no re-encoding |

In `sources.json`, each `R` is carried as `response.result`. Its `responses` array retains every
response's `profile`, `request`, `result`, `receipt` and `salts`; the record's own `receipt` and
`salts` sit beside `result` when present. Every retained response names an assigned profile.
The verifier trusts profiles out of band (§5.1), never by their presence in a fixture.

`preparation.json` and `preparation.sha256` hold what the verifier must compute: the preparation's
canonical bytes and their digest, recomputed from the retained inputs at the fixture's instant, the
`verifiedAt` of the preparation `preparation.json` holds, which the Runner's manifest gives as the
fixture's `verifiedAt`; an export that retains another preparation in its place, as item 6's old
preparation, may name another instant, one second earlier in the two staged
`changed-binding-old-preparation` vectors. A fixture whose inputs were changed after the run, so
that no preparation can be computed from them, as in item 7's `acquisition-invalid` variants, holds
instead the preparation the run recorded, fixed, and expects the finding the change gives; the
Runner's manifest marks it `retained` `recorded`. The record is the runtime evaluation record,
distinct from the research record in `sources.json`.
The staging manifest gives `requiresBinding` and the expected answer, `expectedResult` with
`expectedBinding` for a reading or `expectedFinding` for a finding, as for every staged vector.
The fixture layout is fixed. The reference Runner prepares the `research` kind since its pull
request 97, and twenty-six fixtures it recorded in this layout are staged; the kind is defined,
and not claimable until a specification version publishes them (§14).

The thirty-ninth vector, `skipped-source-dependency-unavailable`, recorded in Runner pull request
105 at commit `ed1bc2a`, holds §§9.2–9.3's skipped-source form. Its three sources are operations:
`intake` resolves, `sponsor` is acquired but unknown, and `endorsement` is skipped because its
`approver` parameter has no value. It gives a reading with binding `matches`; its preparation
recomputes byte for byte. This holds the common skipped-source form; item 5's recording of a
skipped earlier research source in a reconciliation remains to be recorded.

**The two fixture lists to record.** Each reading or finding variant below calls for a separate
fixture directory in that layout for each of two examples, named `<example>-<item>-<variant>`.
`<example>` and `<item>` are the names below; `<variant>` identifies the individual case, such
as `work-item-triage-presence-optional-omitted`. Refusal variants are reader tests, not fixtures,
until the staging README defines a refusal row form. A fixture is a recording: neither a
synthetic expected digest nor a hand-written receipt stands in for one. The reference Runner
recorded twenty-six, thirteen of each example, in its pull request 97; they are staged, the rest
are not recorded, and no conformance claim is made. The examples are:

- `gtm-company-person`: a company's `company-id` (`text`), `employee-count` (`integer`),
  `revenue` (`decimal`), `active` (`boolean`), `roles` (`text-list`) and `employee-range`
  (`range`); a person's corresponding record has `person-id`, `experience-years`, `allocation`,
  `contactable`, `roles` and `experience-range`, of those same six types. All identifiers and
  observations are synthetic. A copy can write the whole `R.fields` object to a facts target;
  a rule can instead write a found value to a qualification target. The declarations and reads
  are distinct: fields describe research, while the pack still defines qualification policy.
- `work-item-triage`: a work item's `item-id` (`text`), `points` (`integer`), `estimate`
  (`decimal`), `blocked` (`boolean`), `labels` (`text-list`) and `effort-range` (`range`);
  a selected item leads to a child follow-up record of the same types, with its own id. No
  company-domain or person-specific identity rule is built into these fields.

For both examples the item names and expected checks are:

1. `valid-types`: all six types, both integer and decimal ranges, empty and non-empty lists,
   decimal signs and scales, with retained citations and generated admissions; a reading with
   `expectedBinding: "matches"`. Test a source asking for `answer` alone, and one also asking
   for `search` and `page`; both use their assigned profiles and §9's citation order.
2. `presence`: separate valid readings for an omitted optional entry, required `not-found`,
   integer zero, decimal `"0"`, boolean `false` and text `""`. Separate refusals for an omitted
   required entry, `null` entry or value, `null` list item or range endpoint, a numeric decimal,
   mixed or reversed range endpoints, an unknown field and a value on a non-found entry:
   `input-malformed`. No absent, null or false value is replaced by a default.
3. `bounds-and-cites`: recordings at every new maximum and refusal inputs one over each:
   `input-over-bound`. Include an empty declaration list, empty found citation list, duplicate
   field, invalid index (including `-0` or one at or above `responses`' length), duplicate index
   and URL-only citation, all `input-malformed`; the index range is no §12 maximum. Missing
   cited response bytes give `acquisition-missing`. Keep document and nesting bounds in force.
4. `stale-and-conflicting`: fresh receipts carrying an explicitly stale observation, and two
   conflicting typed values with separate citations, yield the declared unknown or fallback
   claim and a reading. A stale entry may have no cited observation. An actually expired receipt
   gives `acquisition-stale`; a plain research rule with a fact `from` of
   `/fields/<name>/values/0/value` gives `input-malformed` (§4.3). This does not test the truth
   of a claimed `found` status.
5. `failed-fallback`: primary `not-found`, secondary `stale`, and a third source's `conflicting`
   entry. The third source's rule names the earlier two, tests their statuses in declared order,
   and derives `unknown` with no resolved target. Include success from secondary, all candidates
   unavailable, and a skipped earlier source with no acquisition, each handled by explicit
   clauses. A needed response absent gives `acquisition-missing`, a bad receipt
   `acquisition-invalid`, a later-source reference or overlapping target `input-malformed`, and
   a matched rule's missing value pointer `read-failed`; none silently tries another source.
6. `changed-binding`: retain `unbound.json` and `binding.json` beside `mapping.json`, the bound
   dialect, as the staging README requires. A second installation changes one generated AI or
   web assignment and its matching trusted profile. Every retained response's profile reference
   names its new assignment, and its receipt verifies under that profile; all earlier checks
   pass. With the old preparation fixed, the valid new bound dialect gives `preparation-differs`;
   an old profile digest, wrong model, missing capability or non-generated profile gives
   `profile-mismatch`. A binding for another published
   digest, a partial assignment or an extra capability gives `input-malformed`. A separately
   recorded preparation under the second binding may read; the first is not relabelled.
7. `changed-response`: change a retained result with its receipt and the independent expected
   preparation fixed: `acquisition-invalid`. Change `R.fields` under its own fixed receipt:
   the same finding. Without that receipt, a field change affecting a derived claim gives
   `preparation-differs`; a well-formed change to an unread field need not give a finding.
   With no record receipt, reorder responses, updating indices to cite the same responses,
   with the preparation fixed: the changed citation order gives `preparation-differs`. Replay
   makes no model or web call.
8. `selected-parent-child`: retain the selected parent and the resulting child using
   [RFC 0020](../rfcs/0020-workflow.md) §§3–5 and §11's output, selection and execution records.
   A stage's output pointer resolves in prepared facts, never directly in `R`; `cardinality`
   `one` can project the copied fields object. The selected payload's `/company-id/value` or
   `/item-id/value` projects to the next case under that workflow's typed bindings. Presence,
   generated influence, closed offered sets and parentage use its rules. Its §11 acceptance
   construction remains the two-stage `operation` run; this research plan neither replaces
   that demonstration nor changes the workflow's version or refusal codes. The analogous
   research recordings wait for research support. Workflow version 1 admits a research stage
   under RFC 0020 §4 once a Runner pins the stage's release form and encoding
   ([judgment-pack-runner#88][research-preparer]), as RFC 0020's round 2
   ([judgment-pack-spec#177][workflow-round-2]) decides; until then no research stage can be
   frozen or verified. The research recording is beside the operation demonstration, not in
   place of it.

[research-preparer]: https://github.com/Judgment-Pack/judgment-pack-runner/issues/88
[workflow-round-2]: https://github.com/Judgment-Pack/judgment-pack-spec/pull/177

The staging manifest's existing `reading` and `finding` rows keep their meanings. Malformed
and over-bound variants are reader tests under §11, with the exact refusal report as expected
output, not fixtures, until the staging README defines a refusal row form.
No manifest or file under `conformance/` is added by this plan. (No vector decides this.)

**Refusals.** Before it recomputes anything, it refuses the reading, which then reports nothing but
the refusal, at the first of these phases that fails, in this order:

0. **profile negotiation**, before the byte-bound checks below and before reading any
   supplied document for interpretation. Only a resource-bounded scan of the dialect root
   sufficient to identify its `profile` declaration precedes negotiation; it performs no
   case, acquisition, preparation or record reading. A recognized profile the reader does
   not support gives exactly `profile-unsupported`, naming that profile, even when another
   document exceeds a base bound. Unknown or malformed declarations give `input-malformed`.
   If the bounded scan cannot identify a declaration (including malformed dialect bytes),
   the existing byte/syntax refusal order below applies. Otherwise a supporting reader
   selects that profile's ceilings from Core §4.1 before continuing. This scan is the sole
   exception to the rule that byte bounds precede document reading;
1. the bounds of §12 that are measured on bytes — a document's size, its nesting (the case
   document's at 32 levels under base), and each number literal's characters and exponent —
   using the negotiated profile's ceilings, taken on every document before full document reading: `input-over-bound`;
2. every document read as §1 reads one, and the record as one line: `input-malformed`;
3. the bounds of §12 that are counts — the sources, the parameters in a scope, the clauses of a
   rule, the conditions one `all` or `any` lists, the `unwrap` pointers, the fact and evidence
   targets, the retained responses per `research` source (at most 64), and every research field,
   text, list, observation, citation, capability and read-source maximum in §12; also the
   endpoint-scope entry count and bytes per entry (§5.1); and the nesting of each acquisition's
   result, each page of a paged source being an acquisition; and, in format `4.1.0`, `maxPages` and
   the number of pages retained for one paged source (§2.3.7), taken wherever measurable before any
   form: `input-over-bound`.
   Type-dependent maxima measure each value by its field's declared `type` when that `type`
   is one of §4.3's six types, and not otherwise;
4. a dialect document that is an object whose `version` is an integer of a version this document
   defines, `2` or `3`, that the verifier does not read, or whose `formatVersion` is `"4.0.0"` or
   `"4.1.0"`, a format the verifier does not read (§2.2.7, §2.3.11): `version-unread`;
5. every document's form — the dialect against §§2–8, every rule they give it included, and each of
   its sources against §4's members and its kind's, whichever its kind, and each reconciliation
   read against §6.4; the binding document against §4.4; a profile against §5.1 and the key rule;
   the acquisitions against §5.2, including every research field entry against its declaration
   (§4.3), with receipt members checked under finding 3 below; the preparation's `verifiedAt`
   against the timestamp form with an instant; the record against its reading below:
   `input-malformed`;
6. a dialect that names a kind the verifier does not read: `kind-unread`.

The scope maxima are measured in phase 3 wherever measurable, even on a profile of the wrong
shape; an unknown or misplaced `endpointScope`, a malformed entry, or the wildcard on a
`record` profile is `input-malformed` in phase 5, where a profile's form is checked.
The scope's binding restrictions, including an impossible literal `web` URL, are finding 1.
A receipt's scope match is check 3 within finding 3, in retained-response order. A preparer's
request admission runs after parameters resolve and before that request is sent; it does not
add an offline check of the requested URL. (The vectors `endpoint-scope-endpoint-outside` and
`endpoint-scope-redirect-outside` decide a receipt's scope match as check 3; no vector decides the
other rules here.)

Some bounds are measured later, because they cannot be measured sooner: an unwrapped string's
bytes, and the nesting and number literals of the value it holds, are measured when it is
unwrapped (§6.1), during recomputation; and in format `4.0.0` a list parameter's elements and their
bytes, when the parameter takes its value (§2.2.7). Over them the reading is refused,
`input-over-bound`, with nothing reported but the refusal. The nesting of §6.4's combined value is likewise measured
when it is formed, before its rule runs, with the same refusal. So, in format `4.1.0`, are a paged
source's next reference, whose bytes are measured when §2.3.4's step 5 reads it, and its joined
value, whose nesting is measured when it is formed, before the read applies (§2.3.7).

**Findings.** Otherwise it recomputes the preparation at the given preparation's `verifiedAt`, by
§§3–9, and ends the reading at the first of these findings, in this order, reporting that one:

1. `profile-mismatch` (§5.1, §4.1, §4.4), the sources taken in their order, and within a `research`
   source its AI profile first, its web profiles in `search`, `page` order when assigned, then
   each retained response's profile in `R.responses` order;
2. for the case: `parameter-invalid` (§3), its parameters in their order, then `read-failed` for its
   read (§6.2), in format `4.0.0` its copy's and then its rule's (§2.2.1);
3. for each source in its order: `parameter-invalid` for a source parameter it declares, in their
   order (§3); then, for its acquisition and its read, `acquisition-missing`,
   `acquisition-unexpected`, `acquisition-invalid`, `acquisition-stale`, `acquisition-sessions`
   (§5.2), `calculation-invalid` (§7) and `read-failed` (§6), in that order. For a paged source (§2.3.4),
   after its `parameter-invalid`: when it is skipped and has a member, `acquisition-unexpected`, and
   nothing more for it. Otherwise its pages, from page 0, completing one page before the next, each
   in this order: `acquisition-missing` when the page is not retained; `acquisition-invalid`;
   `acquisition-stale`; `acquisition-sessions`; then `read-failed` for the page's own read: its
   `items` array, `next`'s parent, the next reference's spelling, and a repeated reference. After
   the last page the walk takes, `acquisition-unexpected` for a page retained after it. Then
   `read-failed` for the source's read over the joined value. So, unlike an unpaged source's, a paged
   source's findings interleave page by page: page 0's `read-failed` precedes page 1's
   `acquisition-invalid`, and a page's `read-failed` precedes the `acquisition-unexpected` of a page
   retained after the end. A receipt of a later source that names a paged source's session is
   `acquisition-sessions` at that later source, in its place among its own findings. For a
   `research` source,
   check for a missing or unexpected source member first, then apply the acquisition findings to
   each retained response in `R.responses` order, completing one response's checks before the next;
   then check the record's own receipt when present, and apply the source's read to `R`. Each
   receipt is first held to §5.2's form rules: `servedAt` and `acquisition.observedAt` are strings
   with instants, `callIndex` is an integer at least zero, and `sessionId` is a string, not held
   to gateway §3a's token form; otherwise `acquisition-invalid`, before the time and session rules.
   `acquisition-stale` names only a present instant outside the window. (No vector decides this.)
   `acquisition-sessions` names only a well-formed session set that fails §5.2's session rule.
   (No vector decides this.) After the last source, `acquisition-unexpected` for a member of the
   acquisitions that names no source;
4. `admission-refused` (§8.2);
5. **`preparation-differs`**: the recomputed preparation's canonical bytes (§9.5) are not the given
   preparation's, written in that form; a given preparation that cannot be written in that form
   differs;
6. with a record, **`record-inputs-differ`**: the record's `inputs.facts` is not the facts document
   (§8.1), its `inputs.evidence` is not the evidence-availability document, or its `cites`, absent
   being the empty array, is not the preparation's `cites` as a set, each compared as JSON values.
   The citations are compared as sets: a citation either side gives twice is one member of its set,
   and how many times one is given is not compared;
7. with a record that carries a `binding`, **`binding-foreign-kind`**: the record's `binding` is not
   an object whose `kind` is the string `judgment-pack-runner/preparation/1`; no digest is compared;
8. with a record that carries a `binding`, **`binding-mismatch`**: the bytes of the record's
   `binding` are not the preparation's binding (§9.5), byte for byte: another digest, or the same
   members written otherwise, in another order or with whitespace;
9. **`unbound`**: a binding is required, and no record is given or the record carries no
   `binding`.

**Reading the record.** The record is one line, holding neither a line feed nor a carriage return,
that is one JSON object read as §1 reads a document, with an object `inputs`. Its member `binding`
is read by that exact name: a record that names a member `binding` but for case is refused, not read
as one with no binding. Two member names differ **but for case** when they are not equal, and are
equal once each of `A` to `Z` in them is mapped to `a` to `z` and nothing else is: ASCII case only,
with no other folding. A record **carries** a binding when it has a member of that name, whatever
its value: a `binding` that is `null` is carried, and is not of the binding's form (finding 7); a
record with no member of that name carries none, which is no finding unless a binding is required
(finding 9). The member's bytes are those of its value as the line writes them, from its
first character to its last; nothing is canonicalised again. This document reads nothing else of the
record. It does not check the record's signature, its chain or its witness, which the runtime's
reader and the checkpoint witness statement's reader check; a binding commits a preparation only
under a record signature that verifies (§13).

**The reading.** A reading with no finding reports:

- the preparation's **digest**;
- the **binding**: `matches` with a record whose binding matches, `absent` with a record that
  carries none, and `not-checked` with no record;
- the **facts document** and the **evidence-availability document** (§8.1);
- **`targetsByClass`**, an object giving `asserted`, `record` and `generated` each the number of
  lineage entries of that class: every target counted, with a value or without;
- **`unsignedParameters`**, when it is not empty; and
- **`unsignedFreshness`**, when it is not empty.

**`unsignedParameters`** names the parameters a derivation read that no receipt commits. It has an
entry for each source that was acquired, whose read is a rule that was applied (not a skipped
source, not a calculator that did not compute), that has a target, and whose rule's conditions name
a parameter that its own acquisition does not commit. The parameters a rule's conditions name are,
at any depth, `equalsParam`'s `param` and `freshWithin`'s `asOf` and `maxAge`, and not those it only
declares; a rule of version `2.0.0` names more, and in format `4.0.0` the case's rule has an entry
too, before every source's (§2.2.6). A source's own acquisition commits a parameter its request commits (§4.1), and an input
its calculator echoed that is bound to the parameter (§7); another source's receipt commits nothing
for it. An entry is `{"source", "parameters", "targets"}`: the source's name; each such parameter as
`{"name", "kind"}`, ordered by name; and the number of the source's targets. The kinds:

- `runAt`: the parameter `runAt`;
- `ambiguous-text`: a parameter that would be of kind `case`, `local-file` or `upstream`, which the
  source's request carries only in a `$text` that names another parameter too;
- `case`: a case parameter;
- `local-file`: a source parameter from a local-file source;
- `upstream`: a source parameter from an earlier source that has an entry here with a parameter of
  kind `case`, `local-file`, `upstream` or `ambiguous-text`;
- `upstream-runAt`: a source parameter from an earlier source that has an entry here whose
  parameters are all of kinds `runAt` and `upstream-runAt`.

A source parameter from an earlier acquired source that has no entry — whose value its rule derived
from signed values alone, or which it copied from its result — is not named. The entries are in the
order of `sources`.

**`unsignedFreshness`** is `{"against": "preparation.verifiedAt", "verifiedAt": V, "sources": L}`,
`V` the instant and `L` an entry, in the order of `sources`, for each source acquired:
`{"source", "checks", "targets"}`, `checks` being `["acquisition"]`, or
`["acquisition", "calculation"]` for a calculator that computed, and `targets` the number of the
source's targets. Each such freshness was judged against `verifiedAt`, which no receipt covers: a
matching binding in a record whose signature verifies is what commits it (§13).

**The report.** A verifier reports a reading, a refusal or a finding as one JSON object, written in
the preparation's canonical form (§9.5), whose member `result` is `reading`, `refusal` or `finding`.
A refusal is exactly `{"result": "refusal", "refusal": C}`, except `profile-unsupported`
also requires `profile`, the known unsupported name. A finding is exactly
`{"result": "finding", "finding": C}`, `C` its code. A reading is `result` and the members listed
above, exactly: `digest`; `binding`; `facts`, the facts document; `evidence`, the
evidence-availability document; `targetsByClass`; and `unsignedParameters` and `unsignedFreshness`
when they are not empty. A verifier that is a program writes the report on its standard output, as
one line, and exits with status 0 for a reading, 1 for a refusal and 2 for a finding, and with
status 3, writing no report, when it could not run at all, as on an argument it does not take or a
file it cannot open. A verifier that is a library states the same three outcomes in its own idiom.

### 12. Bounds

A verifier holds its inputs to the Runner's bounds (Runner, "Numeric and resource profile"), with
version 3's research bounds added:

- the dialect at most 131072 bytes; the dialect, the case and the acquisitions together at most
  2097152 bytes; the profiles, and a binding document, each at most 65536 bytes; and the preparation
  and the record each at most 8388608 bytes;
- at most 16 sources; 64 retained responses per `research` source; 64 parameters in one scope;
  64 clauses in one rule; 64 conditions listed by one `all` or `any`; four `unwrap` pointers;
  200000 bytes in one unwrapped string; and 256 fact targets and 128 evidence targets;
- at most 32 levels of nesting in a value a read applies to — the case document, a result, an
  unwrapped value — and at most 64 in any document;
- number literals of at most 128 characters, whose exponent, when they have one, has a magnitude of
  at most 308; and
- in format `4.0.0`, §2.2.7's: 16 derived values in one rule; 8192 UTF-8 bytes in one literal; and
  1024 elements in one list parameter's value, each at most 1024 UTF-8 bytes. A `decimal`'s 128
  characters are its type's (§2.2.2), not one of these bounds; and
- in format `4.1.0`, §2.3.7's: `maxPages`, and the pages retained for one paged source, at most 64;
  a next reference at most 8192 UTF-8 bytes; and a joined value nested at most 32 levels. Each
  page's result is a result, held to the 32 levels above.

For research, §4.3's maxima also hold: 64 declared fields and 64 answer entries per source;
64 UTF-8 bytes per field name; 2048 per description; 256 per model name; 4096 per evidence
instruction; 8192 per text value; 64 items per text-list, each at most 1024 UTF-8 bytes;
128 ASCII characters per decimal string, a range endpoint included; 64 conflicting observations
per entry; 64 indices per citation array; three capabilities per source or profile; two web
assignments per source; and 15 earlier sources per reconciliation read (§6.4). Count strings
after JSON decoding. Wrong forms and unmet minima are `input-malformed`; exceeding these maxima
is `input-over-bound`. The document-size and nesting bounds still hold arbitrary retained
results, requests, constraints and the combined value of §6.4. Nothing is truncated to fit.

For endpoint scopes, at most 32 entries per profile and 2048 UTF-8 bytes per entry, counted
after JSON decoding (§5.1). Exceeding either maximum is `input-over-bound` before forms;
wrong forms, duplicate entries and an empty array are `input-malformed`. (No vector decides this.)

Nesting is counted from the document's root at zero, and every object and every array is one level
of it: `{}` is at one level, `{"a": []}` at two, and a document that is a string, a number, `true`,
`false` or `null` at none. On the bytes, a **number literal** is a maximal run, outside strings, of
the characters `0` to `9`, `+`, `-`, `.`, `e` and `E`, and its **exponent** is the digits after its
first `e` or `E`: the run of digits that follows it, or that follows the `+` or `-` after it; a
literal with no such run has no exponent. An unwrapped string's bound is counted on the UTF-8 bytes
of its decoded value.

After profile negotiation (§11 phase 0), exceeding a bound of the selected profile refuses
with `input-over-bound`; a reader MUST NOT process a prefix to fit. The declaration scan is
first; then the selected byte bounds precede full document reading. A reader that lacks the
profile refuses `profile-unsupported` before checking other documents' sizes. A preparer
uses the same order before it writes a preparation.

### 13. What a preparation establishes, and what it does not

A preparation has parts of three natures, and what it establishes differs by part. A
**derivation** — a copy, a rule, a calculated value's lineage, the facts and evidence-availability
documents, the preparation's form and its digest — is recomputable: a verifier that recomputes it
establishes it itself, from the inputs, trusting no one for it. An **acquisition**'s bytes are not
recomputable: they are held by their digest, under a receipt, and what they establish is the
receipt's business, which is byte lineage and not truth, the stance Core §6.3 takes of a source.
For research, each retained response is held this way, and the record itself only when it has its
own receipt. The caller assembles the research record: fields, membership and order are the
caller's assertion, even when a receipt commits the assembled record's bytes. An **asserted**
input is the operator's say, and recomputation shows only that it was carried faithfully. A page
cited by URL alone is no retained response; the claim it supports is the answer's say.

- **The facts and the evidence availability a copy or a rule derived.** Establishes: that these
  facts and this evidence availability were derived from those bytes by these rules, at that
  instant.

  Does not establish: that the rule is right for the pack, or reads what its author meant; that a
  target with no value has none in the system.

- **A derived value or a literal, in a rule of version `2.0.0` (§2.2).** Establishes: that each
  derived value is its built-in's integer arithmetic (§2.2.5) over the values the rule read, and
  each literal the dialect's, recomputed from the inputs without a call, at that instant.

  Does not establish: that an instant or a coordinate it read is true, or names where or when
  anything was; that a sphere is a fit model of the Earth for a purpose, the distance being one on
  the sphere; that anything travelled at a speed derived; that a list or a range a parameter holds
  is the right one, which is the operator's say, and which `unsignedParameters` names.

- **A calculated value's lineage.** Establishes: that the calculator's answer, in the bytes
  acquired, echoed the inputs bound to this case, and reported its tables as of instants within
  the dialect's limits before `verifiedAt`.

  Does not establish: that the calculator is deterministic or calls no model; that its arithmetic
  or its tables are right; that it used only what it echoes; that an `asOf` is true.

- **An acquisition of class `record`, verified under a trusted profile.** Establishes: byte
  lineage: the holder of the gateway key the profile pins signed a receipt that names these bytes
  by their digest, this request by its commitment, this adapter, shape and endpoint, at these
  times; what more the receipt says is the gateway's (gateway §1.2a, §5).

  Does not establish: that the system's record is true, current or complete; that the adapter
  reported its acquisition truly; that the session is sealed or complete, or that the caller did
  not choose among answers; anything once the gateway's key is copied.

- **A paged acquisition, verified.** Establishes: for each page, what an acquisition establishes;
  that the pages are calls 0 to n−1 of one session that no other source of this preparation
  names, chained in that order; that each request after the first is the first with one member set to the reference the
  page before named; and that the loop ended where its pages say, at a page that named no next
  reference or at the declared bound. The joined value's members are formed from those pages
  alone: `last` is derived from `values`, its last element, and a verifier forms it again as it
  forms `end`, `items` and `pages`, so it establishes nothing beyond the pages.

  Does not establish: that the session is sealed, or that no call was made in it after the last
  page (the seal is not read here: RFC 0033, unresolved question 1); that the caller did not
  discard a whole session and begin again; that the source did not change between pages, so that records moved,
  repeated or were skipped; that the joined records are distinct, or complete for any window when
  the loop ended at `bound`; that a reference means what the source says it means; that no other
  preparation, of this run or another, read the same session; that `Q0`'s reference or window
  continues from an earlier run: the starting cursor is the case's, which `Q0` commits, so it is
  absent from `unsignedParameters` and yet only the operator says it is where the last run
  stopped, and a gap of changes skipped between two runs is not shown.

- **An acquisition of class `generated`, a research record above all.** Establishes: the least:
  that each receipt holds its request and returned bytes under its trusted profile; for research,
  this applies to every retained response, and to the record itself when it has its own receipt;
  the declared model and capabilities match the profiles then bound, without establishing actual
  model use.

  Does not establish: that the answer is right, complete or current, or the model's own; that a
  candidate it names exists; that a page it cites says what it quotes, beyond a receipt for that
  page; that the retained set is every answer and every read the run made; that the caller did not
  choose among runs or responses; that the model made a read retained with the answer; that the
  caller's asserted membership and order describe the run; that a field's status, value or
  citation indices are the model's rather than the caller's say; that a cited response supports
  the value it is cited for; that a `stale` or `not-found` status is right; which model answered.

- **An acquisition under a constrained page profile.** Establishes: that each receipt's final
  endpoint lay in the installation's reviewed scope, as the Gateway's adapter testified under
  its signature. The profile digest holds the whole scope. (The vector
  `endpoint-scope-changed-constraint` decides that the digest holds the scope, and the vectors
  `endpoint-scope-endpoint-outside` and `endpoint-scope-redirect-outside` that the final endpoint
  lies in it; no vector decides the other rules here.)

  Does not establish: the page's content or relevance; that the host is public; anything about
  the requested URL's scope or intermediate redirects; that the preparer checked admission. The
  scope holds the URL as written, not what a server serves for it. §5.1's form refuses an
  escaped slash or backslash and a dot segment before a path parameter or an escaped delimiter,
  but no finite list of spellings covers every server's normalization. Spellings that escape
  remain: double encoding such as `%252e`, an overlong UTF-8 dot such as `%c0%ae`, a full-width
  dot or solidus (`%ef%bc%8e`, `%ef%bc%8f`), and a server's own rewriting. That residual stays
  the operator's, as the Gateway's redirect policy already is. A server that folds path case
  causes a false refusal, not an escape: it serves an in-scope page under a spelling the byte
  comparison refuses. Request commitments and result digests still hold their bytes as above.

- **An asserted input: the case, a local file, a parameter no receipt commits.** Establishes: that
  the preparation carried what the operator supplied, faithfully.

  Does not establish: anything about it: an asserted input rewritten with its preparation
  recomputed verifies as the original did; `unsignedParameters` names the parameters a rule read
  on the operator's say.

- **A binding document (§4.4), and the bound dialect it yields.** Establishes: that the bound
  dialect is the published one with each unbound source bound to the profile the binding document
  names.

  Does not establish: that that profile is the one the publisher meant, or reads the system the
  publisher's fixtures were recorded from: the binding document is the installation's statement; a
  record commits the bound dialect, its profile assignments included, and neither the binding
  document's digest, nor the published dialect's, nor the catalog names the binding removes.

- **`verifiedAt`.** Establishes: that every freshness check holds against it.

  Does not establish: that it was the instant of admission: without a binding no signature covers
  it, and a preparation recomputed at another instant verifies as the original does.

- **A binding that matches, in a record whose signature verifies (a check this document does not
  make).** Establishes: that the preparation, its instant included, is the one committed in the
  record when its key's holder signed it.

  Does not establish: anything against the operator, who holds the key and the clock and can
  recompute, write and sign again, which only a checkpoint held independently from before the
  change shows; when anything was prepared: a binding carries no time.

- **A binding that matches, with no signature checked.** Establishes nothing by itself.

Nothing establishes an operator's intent, a source's truth, a model's correctness, or anything the
dialect does not name: a target the dialect does not map is unknown to the evaluation, which its
omission does not guarantee (Runner, "Release checks, runtime and offline verification"). A reading,
and a report built on one, MUST NOT be described as establishing anything listed above as not
established.

### 14. The preparation verifier

An implementation is a *conforming preparation verifier* when, for every reading it admits, it gives
the refusal, the finding or the reading §11 defines, and when it gives every vector's expected answer
in the dialect vectors published with the specification version it names. Its claim takes the form
"a preparation verifier conforming to `spec/dialect.md` of specVersion *X*, reading dialect version
2, or versions 2 and 3, and the kinds *K*, and `operation` of the shapes *S*", and names only
versions, kinds and shapes that the vectors published with that version exercise (§4). The class is
independent of Core's four classes and of the witness-statement reader: none implies it, and it
implies none. It says nothing about a preparer, which this document does not define as a class: a
verifier's agreement with a preparer shows that the two read the format alike, and no more. A claim
of this class MUST NOT be described as establishing anything §13 says a preparation does not
establish.

Until a specification version publishes the dialect vectors, no claim of this class is available.
No claim names format `4.0.0` (§2.2) or `4.1.0` (§2.3): their vectors are hand-written, in no
corpus, and no specification version publishes them.

## Alternatives

- **Leave it the Runner's.** The status quo. Every verifier is built against `MAPPING-V2.md`, which is
  normative for one implementation, moves with its releases, and describes the Runner's service, its
  exports and its journal beside the format, so that a reader must separate the two itself. Coherent
  while the Runner is the only reader; not once a counterparty checks a binding, or the Exchange
  publishes an entry.
- **Cite, without restating.** The specification would name `MAPPING-V2.md` at a commit and bind the
  vectors by their digests. Cheaper, and the bytes would be as fixed. It leaves the text under one
  implementation's governance, so that a correction there silently is, or is not, a correction here;
  and the text would stay the Runner's words for the Runner, which this RFC finds in places describe
  the Runner rather than the format. The maintainer's decision is otherwise.
- **A section of Core §8.2.** Core takes one facts document and "defines no fact namespace, merging,
  or acquisition"; a dialect is acquisition and merging. Every Core version would carry a format no
  Core class reads, and an evaluator would answer to it. A companion document, with its own class,
  keeps the two apart.
- **An extension (Core §9).** An extension is a member of a pack, and an optional one must not change
  Core semantics. A dialect is not part of a pack: one pack is read through many systems, each with
  its dialect, and a pack that carried its dialects would name its systems. Rejected.
- **A profile.** A profile constrains packs, and a dialect constrains nothing in one. The nearest
  draft is [RFC 0003](0003-evidence-reference.md), a candidate profile that keeps an evidence
  reference a bare identifier and leaves the derivation to "the resolving layer". This RFC specifies
  that layer's derivation and its record; RFC 0003 stays the place for a reference convention.
- **The specification's own names.** Renaming `operation`, the binding's scheme or the preparation's
  members would make every recorded binding stop matching, and the vectors would no longer be the
  Runner's bytes. Rejected. The issue calls one kind "a connection's record" and another "an MCP
  query"; both are `operation` here, the name the Runner's documents and vectors write — an operation
  is a tool of a gateway source of shape `mcp`, a SQL tool among them — and `record` is already a
  class.
- **The output side in the same document.** A member of the dialect document would make it no longer
  the Runner's mapping v2 document. Two documents, each with its digest, keep version 2 byte for
  byte.

## Compatibility

- **Packs, documents and evaluators.** Unchanged: no member of any pack, schema or disposition
  changes, and no Core class gains or loses a requirement.
- **The Runner.** Keeps its service, its exports and `verify-run`. Every mapping v2 document it
  accepts is a version-2 dialect document, and its preparation is the format's. No rule the text
  gives a verifier differs from what `verify-run` applies to a preparation, as far as the vectors and
  the Runner's documentation show; where the text takes a position no vector decides, the Runner's
  behaviour is the evidence, and a difference found is a defect in the text (Unresolved question 1).
  On acceptance, the Runner may point `MAPPING-V2.md`'s canonical-form subsection here; that is its
  decision.
- **The runtime.** Unchanged. It records the binding as given and interprets nothing (ADR-0050), and
  the binding's bytes and its digest are unchanged.
- **The gateway.** Unchanged. Its canonical form, its receipt and its decision policy are referenced,
  not restated.
- **The Desk.** Writes this format through the Runner today. A version-3 kind needs a preparer before
  the Desk can write one.
- **Versioning.** The dialect document's version is its `version` member: 2 is the Runner's mapping
  v2; 3 adds the unbound form and the kinds of §4.3, and the reference Runner reads it. A
  preparation's version is its dialect's. The output side has its own `outputVersion`, `"1"`.
  Every object is closed at every level, so a reader that knows a version refuses a member of a
  later one rather than skipping it.
- **On acceptance**, with the landing pull request and not before: Core §1.1's list of normative
  artifacts gains the companion document, normative for the class only; its `export-ignore` is
  removed and the site publishes it as a page of its own; and the vectors wait for the next
  `specVersion`, as the checkpoint witness vectors do.

## Security and privacy

- **Credentials are never in a dialect.** A dialect names an input profile by its id and its digest,
  a connection by its name and a header by its name; a credential, a header's value and a key's
  secret are the gateway's custody. A verifier takes no key and no profile from what it verifies:
  it is given the profiles it trusts, out of band, and holds each key to the key rule before it reads
  anything signed.
- **What a preparation and its acquisitions disclose.** A preparation holds every scope's parameter
  values, every request and every claim: case values, identifiers, the records read. The
  acquisitions hold the results and the salts, and a salt opens its commitment to whoever holds both.
  A verifier given them learns all of it; the Runner's own guidance stands: "distribute it only to
  intended reviewers".
- **A research recipe can carry personal data**, in `question`, `constraints`,
  `fields[].description`, `evidence` and the people, roles and contact details its answers name.
  A dialect published to the Exchange, or to anyone, MUST carry no case, no acquisition and no
  research record; its recipe's `question`, `constraints`, `fields[].description` and `evidence`
  carry the criteria and leave every literal that names a person, a customer or an account — a name,
  an email address, a profile URL, an internal identifier — to a case parameter; and the fixtures
  published with it are synthetic. A publisher strips those before publishing, and a reviewer of an
  entry checks that it did.
- **Resource use.** A verifier reads documents it did not author. §12 bounds the bytes, the sources,
  the retained research responses, the scopes, the clauses, the conditions listed, the unwraps, the
  targets, the nesting and the number literals. Research has at most 64 declared fields and
  64 answer entries per source, 64 bytes per field name, 2048 per description, 256 per model name,
  4096 per evidence instruction, 8192 per text value, 64 list items of 1024 bytes each, 128 ASCII
  characters per decimal string or decimal range endpoint, 64 conflicting observations per entry
  and 64 indices per citation array. String byte bounds use UTF-8. A reading over a bound is
  refused, never truncated. A rule's evaluation is bounded by its clauses and their conditions.
  Receipt verification costs at most one Ed25519 check per receipt: at most 16 sources, each with
  at most 64 retained responses when it is `research`, plus the record's own receipt when present.
  That is at most 1040 receipt signature checks. Both readers measure nesting before parsing.
- **Confusion.** The two canonical forms differ in three characters and in `-0`, and a verifier that
  mixes them gets another digest: two vectors are there for it. A binding that matches, with no
  record signature checked, establishes nothing, and a verifier's report must not say otherwise.
- **No hidden execution.** Templates substitute values and render integers, and nothing in a dialect
  is evaluated as code; a `sql` source's statement is fixed text, its values bound as the provider's
  parameters.

## Conformance

The vectors are the Runner's forty-seven, staged in
[`conformance/dialect/`](https://github.com/Judgment-Pack/judgment-pack-spec/tree/main/conformance/dialect)
byte for byte: nine copied from the Runner's commit `05636ed`, the same files as at its `main`
commit `82116bf`; the tenth, added by the amendment of 2026-10-15, from its `main` commit
`c84e8e6`; the eleventh and twelfth, `version-3-bound` and `unbound-bound-at-import`, of dialect
version 3, from its `main` commit `89cf441`; and the twenty-six research vectors, added by the
amendment of 2026-10-16, from its `main` commit `4352763`; and the thirty-ninth,
`skipped-source-dependency-unavailable`, from commit `ed1bc2a` (Runner pull request 105); and the
fortieth and forty-first, `acquired-dependent-source` and `acquired-dependent-source-unknown`, from
commit `694fe69` (Runner pull request 109); and the forty-second to forty-seventh, the six
`endpoint-scope-` vectors, from commit `10c073c` (Runner pull request 142);
each run as its README says: the dialect, the case, the acquisitions and the profiles, and for a
dialect bound at import its binding
document; the preparation to verify and the record, from the Runner's export; and whether a binding
is required.
The answer expected of the class is in this repository's manifest of them.

| Vector | What it holds | The class's answer |
| --- | --- | --- |
| `valid` | a calculated run, signed, witnessed and bound | a reading, binding `matches` |
| `recomputed-one-second-later` | the export's preparation recomputed a second later, the record as it was | `binding-mismatch` |
| `unbound-record` | a record from before the binding, a binding required | `unbound` |
| `foreign-binding-kind` | the record's binding of another scheme, signed again | `binding-foreign-kind` |
| `changed-table-lineage` | the retained lineage names another instant for a table | `preparation-differs` |
| `disposition-differs-from-audit` | the export's retained result differs from its record | a reading, binding `matches` |
| `unsigned-parameters` | rules that read `runAt`, a case parameter and one in ambiguous text | a reading, binding `absent`, the parameters named |
| `escaped-strings` | a case value holding `&`, `<`, `>` and characters outside ASCII | a reading, binding `absent` |
| `numeric-spellings` | the case parameters `-0`, 2⁵³−1 and −(2⁵³−1) | a reading, binding `matches` |
| `http-shaped-source` | one source of shape `http`, its record from a stand-in of the gateway's `adapter-http`, signed, witnessed and bound | a reading, binding `matches` |
| `version-3-bound` | the calculated run's dialect written as version 3, its source bound; a preparation of version 3, signed, witnessed and bound | a reading, binding `matches` |
| `unbound-bound-at-import` | a dialect of version 3 published with its source unbound, its binding document, and the bound dialect the Runner made of them, of shape `http`, signed, witnessed and bound | a reading, binding `matches` |
| `endpoint-scope-two-paths-one-origin` | a research source whose page profile scopes endpoints to `https://docs.example.com/guides`, two pages of one origin | a reading, binding `matches` |
| `endpoint-scope-wildcard-two-origins` | the same under the scope `https://*`, two pages of two origins | a reading, binding `matches` |
| `endpoint-scope-endpoint-outside` | a retained response whose receipt names an endpoint outside the scope at a segment boundary | `acquisition-invalid` |
| `endpoint-scope-redirect-outside` | a request inside the scope whose receipt names the final URL of a redirect to another origin | `acquisition-invalid` |
| `endpoint-scope-changed-constraint` | the profile's scope widened by one entry, its binding naming the digest it had | `profile-mismatch` |
| `endpoint-scope-changed-request` | a retained request changed under a receipt held fixed | `acquisition-invalid` |

They are positive (`valid`, `escaped-strings`, `numeric-spellings`, `unsigned-parameters`,
`http-shaped-source`, `version-3-bound`, `unbound-bound-at-import`), negative (`unbound-record`,
`changed-table-lineage`) and adversarial
(`recomputed-one-second-later`, `foreign-binding-kind`, the one second and the re-signed record
being what an operator who rewrote a record would do). `disposition-differs-from-audit` is answered otherwise than `verify-run` answers it:
it alters the Runner's export, whose retained result is no part of a preparation or a record, and the
class reads its preparation and its record as the valid case's.

The twenty-six research vectors, named `<example>-<item>-<variant>`, are thirteen runs of each of
§11's two examples, `gtm-company-person` and `work-item-triage`, each a dialect of version 3 bound
at import, its responses recorded from a stand-in of a gateway. `valid-types-all-six`, the six
`presence-` variants, `stale-and-conflicting-unknown`, the two `failed-fallback-` variants and
`changed-binding-second-installation` are positive, each a reading, binding `matches`;
`changed-binding-old-preparation`, the second installation's export retaining the first
installation's preparation, is negative, `preparation-differs`; and the two `changed-response`
vectors, a retained result or the record's answers changed under a receipt held fixed, are
adversarial, `acquisition-invalid`, their preparation the one the run recorded
(`retained: "recorded"`).

The thirty-ninth, `skipped-source-dependency-unavailable`, is positive, a reading whose binding
`matches`. Its skipped source keeps the claim, status `unknown` and reason
`dependency-unavailable`; each of its two target entries names both declared source parameters,
including the one with a value, in `dependencies`, in parameter-name order. It has no acquisition
or citation, and its entries have no receipt. The acquired sources' entries have no `dependencies`.

The fortieth and forty-first, `acquired-dependent-source` and `acquired-dependent-source-unknown`,
are positive, each a reading whose binding `matches`. Their third source is acquired with both
declared source parameters valued and carried into its request, its claim `resolved` in the
fortieth and `unknown` in the forty-first; each of its two target entries carries its receipt and
names both parameters in `dependencies`, in parameter-name order, as the thirty-ninth's do. No
other source's entries carry `dependencies`. Neither reader was changed to read them.

The six `endpoint-scope-` vectors are runs of one research source, `company-pages`, of dialect
version 3 bound at import, whose page profile carries `endpointScope` in place of one endpoint
(§5.1, round 15), their responses recorded from a stand-in of the gateway's web adapter. Two are
positive, each a reading whose binding `matches`: `endpoint-scope-two-paths-one-origin`, two pages
at different paths of one origin under the scope `https://docs.example.com/guides`, and
`endpoint-scope-wildcard-two-origins`, two pages of two origins under `https://*`. The other four
are altered copies of the first's run. Three are adversarial, `acquisition-invalid`, their
preparation the one the run recorded (`retained: "recorded"`): `endpoint-scope-endpoint-outside`,
a retained response whose receipt names an endpoint under `/guides-archive`, outside the scope at
a segment boundary; `endpoint-scope-redirect-outside`, a request inside the scope whose receipt
names the final URL of a redirect to another origin; and `endpoint-scope-changed-request`, a
retained request changed under a receipt held fixed. `endpoint-scope-changed-constraint`, the
profile's scope widened by one entry while the binding names the digest it had, is
`profile-mismatch`, likewise `recorded`. No reader was changed to read them.

**Kinds.** The vectors exercise the case and `operation`, of shapes `mcp` and `http`, in version 2,
and in version 3 an `operation` bound and one unbound, of shape `http`, with its binding document,
and `research`, unbound and bound at import to AI and web profiles; and no other kind:
`selected-file`, `operation` of shape `airbyte`, `http`, `sql` and `web`, and the output side have
none. No specification version publishes any of the vectors, so none is
claimable.

**What no vector holds.** `unwrap`; a calculator that did not compute; timestamp parameters;
a receipt that fails, but over a result changed after the run (the two `changed-response`
vectors), a receipt that fails check 3 (`endpoint-scope-endpoint-outside` and
`endpoint-scope-redirect-outside`) or check 4 (`endpoint-scope-changed-request`);
a stale acquisition or table; a broken session form; a refusal at
a bound; a paged acquisition; a request of shape `http` other than the tenth vector's — by `POST`,
with a `body`, with no `query`, or a connection's; a kind of version 3 other than `operation` and
`research`, and a
binding document or a profile bound that is refused, beyond the one
`endpoint-scope-changed-constraint` holds; and the positions of Unresolved question 1,
the six choices among them. The repository's tests hold the two readers to some of these
with altered copies of a vector — a result changed by a byte, an instant past `maxAge`, a profile's
digest, beyond the one `endpoint-scope-changed-constraint` holds, a reader
that writes `-0` as `0` or `&` as it is — but those are this repository's checks of
its readers, not vectors: they are not the Runner's bytes, and no claim could cite them.

**What this repository checks.** Every vector file to the SHA-256 the Runner's manifest gives it, and
the Runner's manifest and README to the SHA-256 this repository records; both readers over every
vector; the counts; and this section's equality with the companion document's §§1–14.

## Implementation

1. **`tools/dialect_verify.py`**, the first reader, written from the text by the text's author with
   the vectors in view (Evidence), at `f821757` and corrected at `3c9520a`. It reads dialect version
   2 and the kind `operation`, and refuses every other kind as `kind-unread`. Since the amendment of
   2026-10-15 it reads `operation` of shapes `airbyte`, `mcp` and `http`. Since the eleventh and
   twelfth vectors were staged it reads dialect version 3 as well, the unbound form with its binding
   document among it. Since the pull request for issue #176 it reads `research` as the
   research-contract amendment defines it, bound directly or through a binding document, and
   refuses `http`, `sql` and `web` as `kind-unread` after checking their forms. Since the pull
   request for issue #185 it gives round 9's receipt answers (§5.2, §11). Round 12 corrects its
   skipped-source form to the Runner's, which the thirty-ninth vector holds (§§9.2–9.3).
2. **`tools/dialect-verify-ts/`**, the second reader, written from the companion document's text
   alone, in TypeScript, by a different author, under the protocol the Evidence records, at
   `e2d41c5`. It reads the same versions and kind, and refuses the rest as the first does. The
   amendment of 2026-10-15 extended it as it extended the first, by the same author, which adds
   nothing to its independence (the Amendment, "The evidence"); and so did the staging of the
   eleventh and twelfth vectors, which extended both readers to version 3, by one author who had
   read both.
   The pull request for issue #176 extended both to read `research` as the research-contract
   amendment defines it, by one author who had read both, from the text: that adds nothing to the
   second's independence, and the two readers' agreement on the contract's hand-written documents
   is that author's. The pull request for issue #185 corrected both to round 9's receipt answers
   (§5.2, §11), by one author who had read both, which adds nothing to it either. Round 12
   corrects both readers to the Runner's skipped-source form, with both in view; their agreement
   on the thirty-ninth vector adds no independence.
3. **The Runner**, the reference preparer, with `verify-run`, a third reader of the same bytes in its
   own repository, which reads every vector through the Runner's own code.
4. **The Desk's inputs**, a writer: its mapping editor and import recipes write version-2 documents
   for the Runner today, and the research line (Desk #369, #371) would write the `research` kind.

All four are this project's. The two readers here agree on the vectors, the second written without
sight of the first; a reader by a third organisation — an auditor or a counterparty, written from
this text and the vectors — would strengthen that evidence, and none exists.

## Unresolved questions

1. **The rules no vector decides.** The text takes a position, and marks it, on seven rules that
   neither the Runner's documentation nor its vectors decide: a `{{` with no `}}` and a stray `}}` in a
   `$text`; a copy entry whose source does not resolve, for a fact and for an availability; a copy
   that names a requirement twice; `unknown` written in the evidence-availability document rather than
   left out; generated influence; and facts before evidence. Each was taken
   without the Runner's code. The Runner's behaviour may differ, and a vector from the Runner for
   each is what settles it; until then a difference found is a defect in
   the text. The six choices the two readers recorded (Evidence) are decided in the text now, by the
   maintainer, and no vector decides them either; on the four that are rules of reading — the
   byte-bound scans, "but for case", a `freshWithin` of another declared type and a requirement id's
   form — the Runner's `verify-run` has not been compared. The amendment of 2026-10-15 takes
   positions of its own, each marked: the shape `airbyte`; a connection's request, `POST`, a `body`,
   a template form in `path` and a request with no `query`; the rule that holds `adapter-http`'s
   `query` to string templates; a paged acquisition refused whatever the shape, which is the
   Runner's rule and which no vector shows; and every rule of the unbound form but the bound dialect
   and its digest, which a vector now holds. The amendment that read version 3 adds two refusals,
   of a version-2 member and of a member written empty in version 3 that the Runner's encoding leaves
   out, and the order of `cites` in a preparation with a `research` source. The research
   amendment adds the research replay rule and the fixture layout, also marked as positions no
   vector decides; the fixture layout is no longer one, since the Runner's research vectors are
   in it (the amendment of 2026-10-16). Issue #171's result types, field statuses and citations,
   research profile bindings, reconciliation read and fixture lists were, when it decided them,
   decisions no vector held. The Runner's research vectors hold them since the amendment of
   2026-10-16, but for three points they do not distinguish: the order of a research
   preparation's `cites` against the `callIndex` order, which in those vectors is one order
   (§9.1); the research maxima at their bounds (§12); and the fixture lists' refusal variants,
   which are reader tests and not vectors (§11). The skipped source's outcome and entries are
   resolved by issue #189,
   option A, in round 12: the text takes the Runner's form, held by
   `skipped-source-dependency-unavailable` (§§9.2–9.3).
   Round 9 settles the closed condition list and receipt findings of issue #182, and removes
   the impossible unnamed-response case; no vector decides those rules either.
   Round 13 adds the `web` refusal of a `generated` profile (§5.1), which no vector decides.
   Round 14 adds the `record` class required of a `google-drive` `selected-file`'s `drive` profile
   and binding, and the refusal of a `generated` profile (§5.1; issue #197, option A), which is the
   Runner's rule (Runner, "Supported input and trust configuration") and which no vector decides.
   Round 15 adds the page-only `endpointScope` form, digest and old-reader refusal; its grammar,
   URL identity, wildcard reach and deferred per-case narrowing; final-endpoint replay and
   request admission; the form, binding and acquisition findings and their order; the bounds;
   and what a constrained profile establishes (§§5.1, 5.2, 11–13; issue #199, direction A).
   Each is marked. Six Runner vectors (Runner pull request 142) now decide four parts: the scope
   match and the final endpoint held, an endpoint of the constrained form outside the scope being
   `acquisition-invalid` (§§5.1, 5.2 check 3, 13); a path prefix at a segment boundary and the
   wildcard's admission of two origins (§5.1); the digest holding the scope, a changed scope
   being `profile-mismatch` (§§5.1, 13); and check 4 over the retained request (§5.1). Reader
   controls alone hold the rest; no Runner vector decides it.
   Round 16 adds the refusal, in the constrained page form, of an escaped slash or backslash and
   of a dot segment before a segment's first `;` or escaped delimiter, and what a scope cannot
   hold (§§5.1, 13; issue #214, option C). Each refusal is marked; no vector decides it.
2. **The kinds without vectors.** `selected-file`'s snapshot form is not stated here, and the four
   version-3 kinds are proposed, `research` alone with a preparer. When a kind gets a preparer and
   vectors, and whether its request forms here survive the first implementation, is open. So for
   `operation` of shape `airbyte` (question 10); the unbound form has both (question 11). The
   research replay rule and fixture layout are fixed, and `research` has both since the amendment
   of 2026-10-16 (question 14); `http`, `sql` and `web` have neither. A `web` reader must hold
   §5.1's class check, including its refusal, with a vector once a Runner prepares the kind
   (§4.3; issue #195, round 13).
3. **Whether `research` belongs in the first version that adds kinds.** It establishes the least, its
   record's form and fixture layout are fixed here (§4.3, §5.2, §11), and the reference Runner's
   first twenty-six fixtures of it are staged (the amendment of 2026-10-16). Its result and
   portable binding contracts are resolved by issue #171 (question 15). The Desk's research work
   (#369) and the Runner's deferred model calls over HTTP still leave open when a research record
   is made by a live call rather than a stand-in.
4. **The output side's vectors**, deferred to a later RFC, and whether a reader class should hold an
   output dialect at all, when the gateway holds every write to its policy at the moment of the write.
   And a **release selector**: an output dialect is read in the decision-policy form of the gateway
   release the Status names, `v0.15.0`, and names none itself. Whether it should name the release
   whose form it uses, and what a reader does when a later release changes that form, is open.
5. **The Exchange's entry format** (#142). This document gives an entry's parts — an input dialect,
   an output dialect, profiles by digest, fixtures and the preparation they must produce — and not the
   entry itself, its licence or its governance, which are #142's record to propose.
6. **When it lands, and its versions.** As RFC 0017's first question: whether the companion document
   and its vectors land with the next `specVersion`, and whether the vectors take a `suiteVersion` of
   their own. And whether the dialect keeps the Runner's numbering, which begins at 2.
7. **The binding's scheme** names the Runner, `judgment-pack-runner/preparation/1`, because the Runner
   defined it. A second preparer would write that name too; a scheme named by the specification would
   be a new scheme, not a rename, and whether one is wanted is open.
8. **A preparer class.** This document defines a verifier and no preparer, as the checkpoint witness
   statement defines a reader and no witness. Whether a preparer class is wanted, and what it would be
   held to beyond the vectors, is open.
9. **The evidence bar, what remains.** Two readers agree on the vectors, the second written from the
   text alone (Evidence). What [RFC 0000](0000-rfc-process.md)'s bar still asks, as the maintainer's
   decision on issue #141 states it, is a comment period, which has not run. A reader by a third
   organisation would strengthen the evidence, which today rests on one project's protocol; none
   exists. For the amendment of 2026-10-15, the two readers' agreement is one author's (the
   Amendment, "The evidence"), and a reader by another author would make it independent.
10. **A vector of shape `airbyte`.** The gateway's `adapter-airbyte` answers every read with a page,
    and a paged acquisition is refused (§5.2), so no `airbyte` record is read today and no vector
    holds one. One waits for a preparer that reads a page, item by item, or for an adapter that
    answers one record without a page.
11. **A vector of the unbound form.** It needs a Runner that reads version 3 and binds a dialect at
    import, the Desk's side being
    [Judgment-Pack/judgment-pack-desk#398](https://github.com/Judgment-Pack/judgment-pack-desk/issues/398):
    a fixture recorded under a binding document, whose preparation names the bound dialect's digest.
    Until then the form is defined and not claimable, and how an Exchange entry carries its
    fixtures' binding documents is the Exchange's to fix.
    *Resolved 2026-10-15:* the Runner reads version 3 and binds a dialect at import since its pull
    request 83 (`v0.12.0`), and its vector `unbound-bound-at-import`, recorded under a binding
    document, is staged (the amendment that read version 3). The form is not claimable until a
    specification version publishes the vectors (§14); the Desk's side and how an Exchange entry
    carries its fixtures' binding documents stay open.
12. **The requests of other `http`-shaped sources.** A first draft of the amendment held a request
    of shape `http` to `{method, path, query}`, the form the tenth vector carries. That refused
    `adapter-http`'s `body`, which the Runner admits, and the requests of the gateway's Databricks
    and Azure DevOps connections, which record shape `http` for requests of their own form, naming
    a connection and a read, and which the Exchange's seed entries read.
    *Resolved 2026-10-15, by the maintainer's decision on the pull request that makes the
    amendment:* for a source of shape `http` or `airbyte`, the request is the one the gateway source
    of that shape takes, as its adapter or connection defines it, and the text holds it to being an
    object, to the template rules and to the receipt's commitment, and not to a set of members
    (§4.1); `adapter-http`'s `query`, when present, stays held to string templates.
13. **The published identity in the committed form.** A preparation commits the bound dialect, its
    profile assignments included, and neither the binding document's digest, nor the published
    dialect's digest, nor the catalog names the binding removes (§4.4): a record that binds it
    cannot name the published dialect or its binding, and two published dialects that differ only
    in their catalog names, bound to the same profiles, prepare under one bound digest. Whether the
    published dialect's and the binding document's digests should be carried in the committed form,
    so that a record names the published identity, as the Exchange may want, is open; carrying them
    would change the preparation's form, and so its version.
14. **A research fixture.** Whether verification must reproduce a model's answer is resolved
    by the maintainer's decision of 2026-10-15, filed as issue
    [#161](https://github.com/Judgment-Pack/judgment-pack-spec/issues/161): the acquisition is the
    caller-assembled research record `R`, whose retained responses are checked under their own
    trusted profiles, over their own requests and results, before the read applies to `R`
    (§4.3, §5.2, §11). The recipe is recorded in the dialect and under its digest, never
    re-executed. No model output is produced or compared. The fixture layout is fixed in §11,
    including the staging manifest's expected answer. Until the amendment of 2026-10-16 the
    `research` kind's first fixture waited on a preparer and no vector held it; it remains defined
    and not claimable. Issue #171 adds the GTM company/person and work-item triage fixture lists,
    including typed results, bindings, fallback and selected parent/child records, none of them
    recorded then (§11). Round 9 aligns
    fixture 8 with RFC 0020's round 2: its additional research recording waits for a Runner to pin
    the research stage's release form and encoding ([judgment-pack-runner#88][research-preparer]).
    *Resolved in part 2026-10-16:* the reference Runner prepares `research` since its pull request
    97, and twenty-six fixtures of §11's two examples, recorded by it, are staged (the amendment of
    2026-10-16). They are not claimable until a specification version publishes them (§14).
    Round 12 resolves the common skipped-source form with the operation vector
    `skipped-source-dependency-unavailable` (issue #189, option A); item 5's recording of a
    skipped earlier research source in a reconciliation and fixture 8's recording stay open.
15. **Binding a published research recipe.** Which installation profiles can serve its named
    model and its AI and web capabilities, without publishing local identifiers, was left open
    by §4.3 and by issue #160's decision on the workflow prerequisite.
    *Resolved 2026-10-15, by decision 2 of issue #171:* §§4.4 and 5.1 extend the unbound form to
    research. The source declares `model` and `capabilities`; a binding document assigns its AI
    and web profiles by id and digest, all of class `generated`. An incompatible profile gives
    `profile-mismatch`. The preparation commits the bound dialect alone; replay checks retained
    bytes under those profiles and never establishes answer correctness. The result contract
    and reconciliation are decisions 1 and 3; the fixtures, unrecorded then, are decision 4.
    RFC 0020's round 2 ([judgment-pack-spec#177][workflow-round-2]) resolves its deferral and
    admits a research stage under its §4 once a Runner pins the stage's release form and encoding
    ([judgment-pack-runner#88][research-preparer]); until then none can be frozen or verified.
    Round 9 records that rule here for issue #179. Its operation demonstration remains due;
    the research recording is beside it, not in place of it, and its version is unchanged.
16. **Reconciliation's limits.** Partners are research sources only: an `operation` cannot be a
    fallback partner. The reconciler is always acquired, even when an earlier source found the
    value; if the reconciler is skipped, its target is unwritten. Independent per-field fallback
    does not scale beyond a few fields within the 64-clause and 16-source bounds. Whether to
    admit other source kinds, conditional acquisition or a form that scales to more fields is
    open. Round 9 decides the condition pointers as a closed list (§6.4), with any other pointer
    `input-malformed`; it leaves these limits unchanged.
17. **Dialect format 4.0.0.** The amendment of 2026-11-12 proposes it (§2.2, issue #316) and lists
    its own open questions, a second reader's agreement first. Until the maintainer decides it, the
    format is proposed and not claimable.

**Next revision.** The maintainer's decision of 2026-10-14 on issue #141 scoped dialect version 3
in three parts. The first two are specified by the amendment of 2026-10-15 (above): the record kind
over every gateway source shape, which the maintainer placed in version 2 once the Runner had made
it there ([Judgment-Pack/judgment-pack-runner#79](https://github.com/Judgment-Pack/judgment-pack-runner/issues/79));
and the unbound source form, bound at import, in version 3, the Desk's side being
[Judgment-Pack/judgment-pack-desk#398](https://github.com/Judgment-Pack/judgment-pack-desk/issues/398).
The third, two documents per `both` entry, is the Exchange's entry format,
[Judgment-Pack/judgment-pack-exchange#2](https://github.com/Judgment-Pack/judgment-pack-exchange/issues/2),
and changes nothing in this document.

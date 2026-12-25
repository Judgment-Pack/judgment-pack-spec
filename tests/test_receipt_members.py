"""The staged receipt-member vectors under conformance/receipt-members/: optional, signed members of a version 3
receipt, the first `callRef` (spec/dialect.md §5.2, check 1).

tools/receipt_member_vectors.py writes them, and must write every file again byte for byte. Each receipt's
signature is checked here by Ed25519 arithmetic other than the generator's: the second reader's, over the preparation
that reads the receipt, and Node's own, over the receipt alone. The first reader reads every preparation too, and the
two readers' reports must be equal byte for byte."""

from __future__ import annotations

import base64
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Any

from test_dialect import READER, ROOT
from test_dialect_ts import BATCH, MINIMUM, node_version

MEMBERS = ROOT / "conformance" / "receipt-members"
GENERATOR = ROOT / "tools" / "receipt_member_vectors.py"
SECOND_READER = ROOT / "tools" / "dialect-verify-ts"
PREPARATION_FILES = ("dialect.json", "case.json", "sources.json", "profiles.json", "preparation.json")
# gateway §1.2a, as §5.2's check 1 states a gateway verifier holds `callRef`: 64 lowercase hexadecimal characters
CALL_REF_FORM = re.compile(r"[0-9a-f]{64}")
# The SubjectPublicKeyInfo prefix of an Ed25519 public key (RFC 8410), before its 32 bytes.
ED25519_SPKI = "302a300506032b6570032100"

# Reads {publicKey, context, receipts} on standard input and writes, for each receipt, whether its signature verifies
# under the key by Node's own Ed25519, over the context and the receipt's canonical bytes without `signature`. The
# canonical form here is a few lines: members ordered by name, no white space. It is gateway §1.1's `canon` for the
# receipts given to it, whose every name and string the test holds to printable ASCII without a quotation mark or a
# reverse solidus, and whose every number to a small integer.
NODE_CHECK = """
import { createPublicKey, verify } from "node:crypto";
const chunks = [];
for await (const chunk of process.stdin) chunks.push(chunk);
const { publicKey, context, receipts } = JSON.parse(Buffer.concat(chunks).toString("utf8"));
const canon = (v) => v === null || typeof v !== "object" ? JSON.stringify(v)
  : Array.isArray(v) ? "[" + v.map(canon).join(",") + "]"
  : "{" + Object.keys(v).sort().map((k) => JSON.stringify(k) + ":" + canon(v[k])).join(",") + "}";
const key = createPublicKey({ key: Buffer.from(%s + publicKey, "hex"), format: "der", type: "spki" });
process.stdout.write(JSON.stringify(receipts.map((receipt) => {
  const { signature, ...unsigned } = receipt;
  return verify(null, Buffer.from(context + canon(unsigned), "ascii"), key, Buffer.from(signature, "hex"));
})));
""" % json.dumps(ED25519_SPKI)


def manifest() -> dict[str, Any]:
    return json.loads((MEMBERS / "manifest.json").read_text(encoding="utf-8"))


def prepared(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The rows a preparation verifier reads: those that carry a `preparationVerifier` answer."""
    return [row for row in rows if "preparationVerifier" in row["expected"]]


def files_of(row: dict[str, Any]) -> dict[str, bytes]:
    return {name: (MEMBERS / row["path"] / name).read_bytes() for name in row["files"]}


def receipt_in(sources: bytes) -> dict[str, Any]:
    (member,) = json.loads(sources).values()
    return member["response"]["receipt"]


def with_receipt(files: dict[str, bytes], change: Any) -> dict[str, bytes]:
    """The vector's preparation files with its receipt changed after signing, and not signed again."""
    acquisitions = json.loads(files["sources.json"])
    (member,) = acquisitions.values()
    change(member["response"]["receipt"])
    return {**files, "sources.json": json.dumps(acquisitions).encode("utf-8")}


def first_report(files: dict[str, bytes]) -> str:
    answer = READER.verify(*(files[name] for name in PREPARATION_FILES)).answer
    return READER.preparation_bytes(READER.report(answer)).decode("utf-8")


def code(report: str) -> str:
    result = json.loads(report)
    return "reading" if result["result"] == "reading" else f"{result['result']}:{result[result['result']]}"


def printable(value: Any) -> bool:
    """Every name and string printable ASCII without `"` or `\\`, and every number a small integer."""
    if isinstance(value, dict):
        return all(printable(k) and printable(v) for k, v in value.items())
    if isinstance(value, list):
        return all(printable(v) for v in value)
    if isinstance(value, str):
        return re.fullmatch(r'[ !#-\[\]-~]*', value) is not None
    if isinstance(value, bool) or value is None:
        return True
    return isinstance(value, int) and 0 <= value < 2**31


def drop_call_ref(receipt: dict[str, Any]) -> None:
    del receipt["callRef"]


def change_call_ref(receipt: dict[str, Any]) -> None:
    # one byte of the signed member: its last character, another hexadecimal digit of the same case
    last = receipt["callRef"][-1]
    receipt["callRef"] = receipt["callRef"][:-1] + ("0" if last != "0" else "1")


def add_call_ref(receipt: dict[str, Any]) -> None:
    receipt["callRef"] = "0" * 64


class ReceiptMemberVectorTests(unittest.TestCase):
    def node(self) -> str:
        node = shutil.which("node")
        if node is None:
            self.skipTest("no node on PATH; the second reader and the Ed25519 check need Node 22.18 or later")
        found, version = node_version(node)
        if version is None or version < MINIMUM:
            self.skipTest(f"node {found or 'of an unknown version'} is on PATH; they need 22.18 or later")
        return node

    def run_node(self, script: str, data: Any) -> Any:
        run = subprocess.run(
            [self.node(), "--disable-wasm-trap-handler", "--no-warnings", "--input-type=module", "--eval", script],
            input=json.dumps(data).encode("utf-8"),
            capture_output=True,
            timeout=600,
        )
        self.assertEqual(run.returncode, 0, run.stderr.decode("utf-8", "replace")[-4000:])
        return json.loads(run.stdout)

    def node_verifies(self, receipts: list[dict[str, Any]]) -> list[bool]:
        signing = manifest()["signing"]
        for receipt in receipts:
            self.assertTrue(printable(receipt), receipt)
        return self.run_node(NODE_CHECK, {"publicKey": signing["publicKey"], "context": signing["context"],
                                          "receipts": receipts})

    def second_reports(self, cases: list[dict[str, bytes]]) -> list[str]:
        batch = []
        for files in cases:
            named = {"dialect": "dialect.json", "case": "case.json", "acquisitions": "sources.json",
                     "profiles": "profiles.json", "preparation": "preparation.json"}
            encoded = {member: base64.b64encode(files[name]).decode("ascii") for member, name in named.items()}
            batch.append({**encoded, "record": None, "binding": None, "requireBinding": False})
        reports = self.run_node(BATCH % json.dumps(str(SECOND_READER)), batch)
        self.assertEqual(len(cases), len(reports))
        return reports

    def test_the_generator_writes_every_file_again(self) -> None:
        spec = importlib.util.spec_from_file_location("receipt_member_vectors_under_test", GENERATOR)
        assert spec is not None and spec.loader is not None
        generator = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = generator
        try:
            spec.loader.exec_module(generator)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                status = generator.main(["--check"])
        finally:
            del sys.modules[spec.name]
        self.assertEqual(0, status, out.getvalue())

    def test_the_folder_holds_what_the_manifest_names_and_no_more(self) -> None:
        rows = manifest()["vectors"]
        listed = {f"{row['path']}/{name}" for row in rows for name in row["files"]} | {"README.md", "manifest.json"}
        on_disk = {p.relative_to(MEMBERS).as_posix() for p in MEMBERS.rglob("*") if p.is_file()}
        self.assertEqual(sorted(listed), sorted(on_disk))
        self.assertEqual(len(rows), len({row["id"] for row in rows}))
        for row in rows:
            with self.subTest(vector=row["id"]):
                for name, data in files_of(row).items():
                    self.assertEqual(row["files"][name], hashlib.sha256(data).hexdigest(), name)
                # each member's directory is the member's name in kebab case, and the id is its path's
                directory, vector = row["path"].split("/")
                self.assertEqual(directory, re.sub(r"[A-Z]", lambda m: "-" + m.group(0).lower(), row["member"]))
                self.assertEqual(f"{directory}-{vector}", row["id"])

    def test_the_signing_identity_is_rfc_8032_test_1(self) -> None:
        signing = manifest()["signing"]
        from test_dialect import RFC_8032_TEST_1, signer
        self.assertEqual(("RFC 8032, section 7.1, TEST 1",) + RFC_8032_TEST_1,
                         (signing["identity"], signing["seed"], signing["publicKey"]))
        self.assertEqual(hashlib.sha256(bytes.fromhex(signing["publicKey"])).hexdigest()[:32], signing["keyId"])
        self.assertEqual("judgment-pack-gateway/receipt/3:", signing["context"])
        for row in manifest()["vectors"]:
            files = files_of(row)
            receipt = json.loads(files["receipt.json"])
            self.assertEqual(signing["keyId"], receipt["keyId"], row["id"])
            if "preparationVerifier" in row["expected"]:
                self.assertEqual([signing["publicKey"]], [p["publicKey"] for p in json.loads(files["profiles.json"])])

    def test_a_row_holds_the_preparation_files_exactly_when_it_gives_a_preparation_answer(self) -> None:
        # a later member's vector may hold `receipt.json` alone, its row giving no `preparationVerifier` answer
        for row in manifest()["vectors"]:
            with self.subTest(vector=row["id"]):
                read = "preparationVerifier" in row["expected"]
                self.assertEqual(sorted(("receipt.json",) + PREPARATION_FILES) if read else ["receipt.json"],
                                 sorted(row["files"]))
                self.assertEqual(read, "preparationDigest" in row)

    def test_each_receipt_is_the_one_its_preparation_reads(self) -> None:
        for row in manifest()["vectors"]:
            with self.subTest(vector=row["id"]):
                files = files_of(row)
                self.assertEqual(row["receiptKind"], json.loads(files["receipt.json"])["kind"])
                if "preparationVerifier" in row["expected"]:
                    self.assertEqual(json.loads(files["receipt.json"]), receipt_in(files["sources.json"]))

    def test_the_answers_of_a_verifier_that_knows_the_member_and_of_one_that_does_not(self) -> None:
        # §5.2, check 1: a gateway verifier of that release holds callRef to 64 lowercase hexadecimal characters; one
        # that does not know the member tolerates it, and the signature still verifies. The form rule is callRef's, so
        # it is applied to the rows of that member.
        seen = set()
        for row in manifest()["vectors"]:
            with self.subTest(vector=row["id"]):
                receipt = json.loads(files_of(row)["receipt.json"])
                expected = row["expected"]
                self.assertEqual("accepted", expected["verifierThatDoesNotKnowTheMember"])
                self.assertEqual("verifies", expected["signature"])
                if row["member"] != "callRef":
                    continue
                present = "callRef" in receipt
                held = present and isinstance(receipt["callRef"], str) and CALL_REF_FORM.fullmatch(receipt["callRef"])
                self.assertEqual("accepted" if not present or held else "malformed",
                                 expected["verifierThatKnowsTheMember"])
                seen.add((present, bool(held)))
        # a receipt with the member, one without it, and one with it malformed
        self.assertEqual({(True, True), (False, False), (True, False)}, seen)

    def test_the_malformed_member_differs_from_the_present_one_by_its_case_alone(self) -> None:
        by_id = {row["id"]: json.loads(files_of(row)["receipt.json"]) for row in manifest()["vectors"]}
        present, malformed, absent = by_id["call-ref-present"], by_id["call-ref-malformed"], by_id["call-ref-absent"]
        self.assertEqual(present["callRef"].upper(), malformed["callRef"])
        self.assertNotEqual(present["callRef"], malformed["callRef"])
        self.assertRegex(malformed["callRef"], r"\A[0-9A-F]{64}\Z")
        # and otherwise the three receipts are one receipt
        unsigned = lambda r: {k: v for k, v in r.items() if k not in ("callRef", "signature")}  # noqa: E731
        self.assertEqual(unsigned(absent), unsigned(present))
        self.assertEqual(unsigned(absent), unsigned(malformed))
        self.assertEqual(3, len({r["signature"] for r in by_id.values()}))

    def test_each_signature_verifies_under_node_ed25519(self) -> None:
        rows = manifest()["vectors"]
        receipts = [json.loads(files_of(row)["receipt.json"]) for row in rows]
        self.assertEqual([row["expected"]["signature"] == "verifies" for row in rows], self.node_verifies(receipts))

    def test_a_member_changed_after_signing_fails_under_node_ed25519(self) -> None:
        # the control: the same check refuses each receipt with the member changed, removed or added after signing
        by_id = {row["id"]: json.loads(files_of(row)["receipt.json"]) for row in manifest()["vectors"]}
        changed = []
        for vector, change in (("call-ref-present", change_call_ref), ("call-ref-present", drop_call_ref),
                               ("call-ref-malformed", change_call_ref), ("call-ref-absent", add_call_ref)):
            receipt = copy.deepcopy(by_id[vector])
            change(receipt)
            changed.append(receipt)
        self.assertEqual([False] * len(changed), self.node_verifies(changed))

    def test_both_readers_read_every_preparation_alike(self) -> None:
        rows = prepared(manifest()["vectors"])
        cases = [files_of(row) for row in rows]
        second = self.second_reports(cases)
        for row, files, theirs in zip(rows, cases, second):
            with self.subTest(vector=row["id"]):
                mine = first_report(files)
                self.assertEqual(mine, theirs)
                want = row["expected"]["preparationVerifier"]
                self.assertEqual(want["result"], code(mine))
                report = json.loads(mine)
                self.assertEqual(want["facts"], report["facts"])
                self.assertEqual(row["preparationDigest"], report["digest"])
                self.assertEqual(row["preparationDigest"],
                                 "sha256:" + hashlib.sha256(files["preparation.json"]).hexdigest())
                preparation = json.loads(files["preparation.json"])
                self.assertEqual(manifest()["verifiedAt"], preparation["verifiedAt"])
                self.assertEqual(want["outcomes"], {o["name"]: {"status": o["status"], "reason": o["reason"]}
                                                    for o in preparation["outcomes"]})
                self.assertEqual(want["cites"], [[c["sessionId"], c["callIndex"]] for c in preparation["cites"]])

    def test_a_receipt_with_the_member_is_read_as_the_receipt_without_it(self) -> None:
        # §5.2, check 1: no check reads callRef, so it changes no answer. The preparations differ only by the citation's
        # signature, which covers the member.
        by_id = {row["id"]: files_of(row) for row in manifest()["vectors"]}
        absent = by_id["call-ref-absent"]
        without = receipt_in(absent["sources.json"])["signature"]
        for vector in ("call-ref-present", "call-ref-malformed"):
            with self.subTest(vector=vector):
                files = by_id[vector]
                signature = receipt_in(files["sources.json"])["signature"]
                self.assertEqual(absent["preparation.json"],
                                 files["preparation.json"].replace(signature.encode("ascii"), without.encode("ascii")))
                self.assertEqual(json.loads(absent["preparation.json"])["outcomes"],
                                 json.loads(files["preparation.json"])["outcomes"])

    def test_both_readers_find_a_member_changed_after_signing(self) -> None:
        # check 2's signature covers the member: changed by one byte, removed or added after signing, the receipt
        # fails check 2, `acquisition-invalid`, under both readers
        by_id = {row["id"]: files_of(row) for row in manifest()["vectors"]}
        cases = [with_receipt(by_id["call-ref-present"], change_call_ref),
                 with_receipt(by_id["call-ref-present"], drop_call_ref),
                 with_receipt(by_id["call-ref-malformed"], change_call_ref),
                 with_receipt(by_id["call-ref-absent"], add_call_ref)]
        second = self.second_reports(cases)
        for files, theirs in zip(cases, second):
            mine = first_report(files)
            self.assertEqual("finding:acquisition-invalid", code(mine))
            self.assertEqual(mine, theirs)

    def test_the_readme_names_every_vector_and_its_answers(self) -> None:
        readme = (MEMBERS / "README.md").read_text(encoding="utf-8")
        rows = manifest()["vectors"]
        table = [line for line in readme.splitlines() if line.startswith("| [`")]
        self.assertEqual(len(rows), len(table))
        for row, line in zip(rows, table):
            with self.subTest(vector=row["id"]):
                expected = row["expected"]
                cells = [cell.strip() for cell in line.strip("|").split("|")]
                self.assertEqual(f"[`{row['id']}`]({row['path']}/)", cells[0])
                self.assertEqual([f"`{expected['signature']}`", f"`{expected['verifierThatKnowsTheMember']}`",
                                  f"`{expected['verifierThatDoesNotKnowTheMember']}`",
                                  f"`{expected.get('preparationVerifier', {}).get('result', 'none')}`"], cells[2:6])


if __name__ == "__main__":
    unittest.main()

"""The staged action receipt vectors (conformance/action-receipt/README.md).

No verifier of this repository reads an action receipt, so these tests hold the vectors, not a
reader: each file has the SHA-256 its README records, names itself, states its expected verdict in
the form the README gives, and is signed by the gateway's published test key under the prefix its
verdict rests on. A form check of the approvals, the scope and the dry-run receipt, computed from
each vector's bytes, agrees with each stated verdict. The signature equation is the repository's
own (tools/dialect_verify.py).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import dialect_verify  # noqa: E402

VECTORS = ROOT / "conformance" / "action-receipt"
README = VECTORS / "README.md"
PUBLIC_KEY = bytes.fromhex("fc9fa9b25640778d85953a5e1b4618cb8223565b6f566f739c73035079d7681b")
KEY_ID = "ddb406e95cad582adc111a7d6fbff25d"
RECEIPT = b"judgment-pack-gateway/receipt/3:"
DRY_RUN = b"judgment-pack-gateway/dry-run/1:"
SEAL = b"judgment-pack-gateway/seal/2:"
SEAL_V3 = b"judgment-pack-gateway/seal-version/3:"
ROW = re.compile(r"^\| \[`([^`]+)`\]\([^)]+\) \| [^|]+ \| ([^|]+) \| `([0-9a-f]{64})` \|$")
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
SALT = re.compile(r"[0-9a-f]{64}")
DRY_RUN_REQUIRED = {"dryRunVersion", "authority", "keyId", "servedAt", "signature", "source", "action"}
DRY_RUN_OPTIONAL = {"scope", "delegation", "alg"}
DRY_RUN_ACTION_REQUIRED = {"requester", "decision", "cites", "tool", "request"}
DRY_RUN_ACTION_OPTIONAL = {"policy", "approvals", "approvalsResolved"}


def canon(value: object) -> bytes:
    """Gateway §1.1 for the ASCII values these vectors hold: code point order, no whitespace."""
    text = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    text.encode("ascii")
    return text.encode("utf-8")


def verifies(prefix: bytes, signed: dict) -> bool:
    body = {name: value for name, value in signed.items() if name != "signature"}
    return dialect_verify.signature_verifies(PUBLIC_KEY, prefix + canon(body), bytes.fromhex(signed["signature"]))


def of_identifier_form(value: object) -> bool:
    """1 to 128 bytes, no tab or line feed. Every vector is ASCII, so display policy 1 adds nothing here."""
    return isinstance(value, str) and 1 <= len(value.encode("utf-8")) <= 128 and not {"\t", "\n"} & set(value)


def approvals_of_their_form(action: dict) -> bool:
    """Gateway §1.2a's action.approvals and action.approvalsResolved, from the bytes alone."""
    if "approvals" not in action:
        return "approvalsResolved" not in action
    approvals = action["approvals"]
    if not isinstance(approvals, list) or not 1 <= len(approvals) <= 8:
        return False
    if "approvalsResolved" in action and action["approvalsResolved"] is not True:
        return False
    for entry in approvals:
        if not (isinstance(entry, dict) and set(entry) == {"kind", "id", "digest"}
                and entry["kind"] in ("single", "standing") and of_identifier_form(entry["id"])
                and isinstance(entry["digest"], str) and DIGEST.fullmatch(entry["digest"])):
            return False
    return len({entry["id"] for entry in approvals}) == len(approvals)


def receipt_form_holds(receipt: dict) -> bool:
    if receipt.get("receiptVersion") != "3":
        return False
    if "scopeSalt" in receipt and ("scope" not in receipt or not isinstance(receipt["scopeSalt"], str)
                                   or not SALT.fullmatch(receipt["scopeSalt"])):
        return False
    if "scope" in receipt and not of_identifier_form(receipt["scope"]):
        return False
    return receipt.get("kind") != "action" or approvals_of_their_form(receipt["action"])


def dry_run_form_holds(receipt: dict) -> bool:
    """Gateway §1.2c's member table, its scope and its action's approvals."""
    action = receipt.get("action")
    return (DRY_RUN_REQUIRED <= set(receipt) <= DRY_RUN_REQUIRED | DRY_RUN_OPTIONAL
            and receipt["dryRunVersion"] == "1" and isinstance(action, dict)
            and DRY_RUN_ACTION_REQUIRED <= set(action) <= DRY_RUN_ACTION_REQUIRED | DRY_RUN_ACTION_OPTIONAL
            and ("scope" not in receipt or of_identifier_form(receipt["scope"]))
            and approvals_of_their_form(action))


def readme_rows() -> dict[str, tuple[str, str]]:
    rows = {}
    for line in README.read_text(encoding="utf-8").splitlines():
        match = ROW.match(line)
        if match:
            rows[match.group(1)] = (match.group(2), match.group(3))
    return rows


def vectors(family: str) -> list[tuple[str, dict]]:
    return [(path.relative_to(VECTORS).as_posix(), json.loads(path.read_text(encoding="utf-8")))
            for path in sorted((VECTORS / family).glob("*.json"))]


class ActionReceiptVectorTests(unittest.TestCase):
    def test_the_readme_pins_every_file(self) -> None:
        rows = readme_rows()
        on_disk = sorted(path.relative_to(VECTORS).as_posix() for path in VECTORS.rglob("*")
                         if path.is_file() and path != README)
        self.assertEqual(on_disk, sorted(rows))
        self.assertIn(f"This directory holds {len(on_disk)} vectors", README.read_text(encoding="utf-8"))
        for path, (_, digest) in rows.items():
            with self.subTest(path=path):
                self.assertEqual(digest, hashlib.sha256((VECTORS / path).read_bytes()).hexdigest())

    def test_each_vector_names_itself_and_states_its_verdict(self) -> None:
        rows = readme_rows()
        for path, vector in vectors("stores"):
            with self.subTest(path=path):
                self.assertEqual(Path(path).stem, vector["name"])
                self.assertEqual({"name", "note", "authority", "files", "registry", "decisionRecords", "expected"},
                                 set(vector))
                expected = vector["expected"]
                self.assertEqual({"ok", "findings", "observations"}, set(expected))
                statuses = [finding["status"] for finding in expected["findings"]]
                self.assertTrue(statuses)
                self.assertIs(all(status == "ok" for status in statuses), expected["ok"])
                self.assertIsInstance(expected["observations"], list)
                for status in set(statuses) - {"ok"}:
                    self.assertIn(f"`{status}`", rows[path][0])
                for observation in expected["observations"]:
                    self.assertIn(f"`{observation['observation']}`", rows[path][0])
        for path, vector in vectors("dry-run"):
            with self.subTest(path=path):
                self.assertEqual(Path(path).stem, vector["name"])
                self.assertEqual({"name", "note", "receipt", "expected", "asReceipt"}, set(vector))
                expected = vector["expected"]
                self.assertEqual({"ok", "findings"}, set(expected))
                self.assertIs(expected["findings"] == [], expected["ok"])
                stated = rows[path][0]
                verdict = "`ok`" if expected["ok"] else f"`{expected['findings'][0]['status']}`"
                self.assertTrue(stated.startswith(verdict), stated)
                self.assertTrue(stated.endswith(f"as a receipt, `{vector['asReceipt']}`"), stated)

    def test_each_signature_rests_on_the_published_key(self) -> None:
        # A receipt the vector finds signature-mismatch must not verify under the receipt prefix,
        # and every other one must; a dry-run receipt verifies under its own prefix and never under
        # the receipt prefix. So each vector exercises the signature it claims to.
        for path, vector in vectors("stores"):
            mismatched = {(finding["sessionId"], finding.get("callIndex")) for finding in vector["expected"]["findings"]
                          if finding["status"] == "signature-mismatch"}
            for line in vector["registry"].splitlines():
                seal = json.loads(line)
                with self.subTest(path=path, seal=seal["sessionId"]):
                    self.assertEqual(KEY_ID, seal["keyId"])
                    self.assertTrue(verifies(SEAL_V3 if seal.get("sealVersion") == "3" else SEAL, seal))
            for name, text in vector["files"].items():
                if not name.startswith("receipts/"):
                    continue
                receipt = json.loads(text)
                with self.subTest(path=path, receipt=name):
                    self.assertEqual(canon(receipt) + b"\n", text.encode("utf-8"))
                    self.assertEqual(KEY_ID, receipt["keyId"])
                    if "dryRunVersion" in receipt:
                        self.assertTrue(verifies(DRY_RUN, receipt))
                        self.assertFalse(verifies(RECEIPT, receipt))
                        continue
                    key = (receipt["sessionId"], receipt["callIndex"])
                    self.assertIs(key not in mismatched, verifies(RECEIPT, receipt))
        for path, vector in vectors("dry-run"):
            receipt = json.loads(vector["receipt"])
            statuses = [finding["status"] for finding in vector["expected"]["findings"]]
            with self.subTest(path=path):
                self.assertEqual(canon(receipt), vector["receipt"].encode("utf-8"))
                self.assertIs("key-mismatch" not in statuses, KEY_ID == receipt["keyId"])
                under_receipt = "signature-mismatch" in statuses
                self.assertIs(under_receipt, verifies(RECEIPT, receipt))
                self.assertIs(not under_receipt, verifies(DRY_RUN, receipt))

    def test_an_independent_form_check_agrees_with_each_verdict(self) -> None:
        # The form rules of the approvals, the scope and the dry-run receipt, computed from each
        # vector's bytes and not from its README: a receipt out of its form must be stated malformed,
        # and one of its form is stated by its key and signature alone.
        ladder = ("ok", "malformed", "signature-mismatch")
        for path, vector in vectors("stores"):
            stated = {(finding["sessionId"], finding.get("file") or f"{finding['callIndex']}.json"): finding["status"]
                      for finding in vector["expected"]["findings"] if finding["status"] in ladder}
            for name, text in vector["files"].items():
                if not name.startswith("receipts/"):
                    continue
                _, session, file = name.split("/")
                receipt = json.loads(text)
                computed = "ok" if receipt_form_holds(receipt) else "malformed"
                if computed == "ok" and not verifies(RECEIPT, receipt):
                    computed = "signature-mismatch"
                with self.subTest(path=path, receipt=name):
                    self.assertEqual(computed, stated.get((session, file)))
        for path, vector in vectors("dry-run"):
            receipt = json.loads(vector["receipt"])
            if not dry_run_form_holds(receipt):
                computed = ["malformed"]
            elif receipt["keyId"] != KEY_ID:
                computed = ["key-mismatch"]
            else:
                computed = [] if verifies(DRY_RUN, receipt) else ["signature-mismatch"]
            as_receipt = "malformed" if not receipt_form_holds(receipt) else (
                "ok" if verifies(RECEIPT, receipt) else "signature-mismatch")
            with self.subTest(path=path):
                self.assertEqual(computed, [finding["status"] for finding in vector["expected"]["findings"]])
                self.assertEqual(as_receipt, vector["asReceipt"])


if __name__ == "__main__":
    unittest.main()

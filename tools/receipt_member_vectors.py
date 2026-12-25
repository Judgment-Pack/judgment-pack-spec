#!/usr/bin/env python3
"""Writes the staged receipt-member vectors under conformance/receipt-members/: for each optional, signed member of
a version 3 receipt, one directory, holding one directory per vector; and manifest.json.

    python3 tools/receipt_member_vectors.py [--check]

The first member is `callRef` (spec/dialect.md §5.2, check 1): a receipt that carries it, the same receipt without
it, and one whose `callRef` is not of the form a gateway verifier holds it to. Every expected answer is written here
by hand, from the text, before the reader is run: each receipt's signature, the answer of a verifier that holds the
member to its form and of one that does not know the member, and the reading of the preparation that reads the
receipt. The receipts and their signatures are formed here, under RFC 8032 section 7.1 TEST 1's published seed. The
reader (tools/dialect_verify.py) is used for the canonical form, the Ed25519 arithmetic and each preparation's
recomputation, which is then held to the hand-written answer; the script stops at the first disagreement. That
recomputation checks each signature on the arithmetic the receipts are signed with, so tests/test_receipt_members.py
checks each again with Ed25519 arithmetic that shares none: the second reader's, and Node's own.
With --check it writes nothing and exits 1 when a file it would write differs from the one on disk.
"""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "conformance" / "receipt-members"
_SPEC = importlib.util.spec_from_file_location("dialect_verify_for_receipt_members",
                                               ROOT / "tools" / "dialect_verify.py")
assert _SPEC is not None and _SPEC.loader is not None
READER = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = READER
_SPEC.loader.exec_module(READER)

# RFC 8032 section 7.1, TEST 1: the published seed, its public key, and the signature of the empty message.
SEED = "9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60"
PUBLIC = "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a"
EMPTY_MESSAGE_SIGNATURE = ("e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555f"
                           "b8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b")
KEY_ID = hashlib.sha256(bytes.fromhex(PUBLIC)).hexdigest()[:32]
CONTEXT = b"judgment-pack-gateway/receipt/3:"

VERIFIED_AT = "2026-12-01T12:00:00Z"
SERVED = "2026-12-01T11:59:00Z"
SESSION = "receipt-members.session.1"


# --- Ed25519 under the published seed (RFC 8032, 5.1.5 and 5.1.6) ------------------------------------

_H = hashlib.sha512(bytes.fromhex(SEED)).digest()
_A = int.from_bytes(_H[:32], "little") & ((1 << 254) - 8) | (1 << 254)
_PUBLIC = READER._encode(READER._multiply(_A, READER.BASE))
assert _PUBLIC.hex() == PUBLIC


def sign(message: bytes) -> str:
    r = int.from_bytes(hashlib.sha512(_H[32:] + message).digest(), "little") % READER.L
    encoded_r = READER._encode(READER._multiply(r, READER.BASE))
    k = int.from_bytes(hashlib.sha512(encoded_r + _PUBLIC + message).digest(), "little") % READER.L
    return (encoded_r + ((r + k * _A) % READER.L).to_bytes(32, "little")).hex()


assert sign(b"") == EMPTY_MESSAGE_SIGNATURE


def text(value: Any, indent: int, sort_keys: bool = False) -> bytes:
    return (json.dumps(value, indent=indent, ensure_ascii=False, sort_keys=sort_keys) + "\n").encode("utf-8")


def canon_of(value: Any) -> bytes:
    return READER.canon(READER.read_document(json.dumps(value).encode("utf-8"), "a value"))


def digest(value: Any) -> str:
    return READER.digest_of(canon_of(value))


# --- The preparation that reads an acquisition receipt --------------------------------------------------

ADAPTER = {"name": "adapter-mcp", "version": "stand-in",
           "digest": "sha256:" + hashlib.sha256(b"stand-in adapter").hexdigest()}
PROFILE = {"id": "tickets", "publicKey": PUBLIC, "class": "record", "source": "tickets/server", "authority": "test",
           "shape": "mcp", "adapter": ADAPTER, "endpoint": "stdio:ticket-server", "tools": ["get-ticket"]}
DIALECT = {
    "formatVersion": "3.0.0",
    "id": "urn:judgmentpack:dialect:receipt-member-vectors",
    "version": "0.1.0",
    "case": {"parameters": {"ticketId": {"pointer": "/ticketId", "type": "string"}}, "facts": [], "evidence": []},
    "sources": [{
        "name": "ticket", "kind": "operation", "profile": "tickets", "profileDigest": digest(PROFILE), "maxAge": 300,
        "arguments": {"tool": "get-ticket", "arguments": {"id": {"$param": "ticketId"}}},
        "read": {"copy": {"facts": [{"target": "/ticket/status", "source": "/status"}], "evidence": []}},
    }],
}
CASE = {"id": "CASE-1", "ticketId": "T-100"}
# §4.1: the source's request, its arguments with the case's ticketId in place of the $param, formed here by hand
REQUEST = {"tool": "get-ticket", "arguments": {"id": "T-100"}}
RESULT = {"id": "T-100", "status": "open"}
SALT = hashlib.sha256(b"receipt-member vectors salt 1").hexdigest()

# Every receipt here is read alike (§5.2, check 1: a receipt with the member is read as the same receipt without
# it would be): one fact; the case, which copies nothing, and the one source, by its copy, resolved; one citation.
READING = {"result": "reading", "facts": {"ticket": {"status": "open"}},
           "outcomes": {"case": {"status": "resolved", "reason": "copied"},
                        "ticket": {"status": "resolved", "reason": "copied"}},
           "cites": [[SESSION, 0]]}


def receipt(change: Callable[[dict[str, Any]], None]) -> dict[str, Any]:
    """The one acquisition receipt of a session, of gateway §1.2a's form, changed and then signed (§5.2, check 2)."""
    unsigned: dict[str, Any] = {
        "acquisition": {"adapter": ADAPTER, "endpoint": PROFILE["endpoint"], "observedAt": SERVED,
                        "peerIdentity": None, "schema": None, "shape": PROFILE["shape"], "snapshot": None,
                        "statement": None, "upstreamToken": None},
        "argumentsCommitment": "sha256:" + hashlib.sha256(
            bytes.fromhex(SALT) + b"args:" + canon_of(REQUEST)).hexdigest(),
        "authority": PROFILE["authority"],
        "callIndex": 0,
        "caller": None,
        "keyId": KEY_ID,
        "kind": "acquisition",
        "prevSignature": None,
        "receiptVersion": "3",
        "resultDigest": digest(RESULT),
        "servedAt": SERVED,
        "sessionId": SESSION,
        "source": PROFILE["source"],
    }
    change(unsigned)
    return dict(unsigned, signature=sign(CONTEXT + canon_of(unsigned)))


# --- The members and their vectors ----------------------------------------------------------------------

# callRef, as a gateway verifier of the reference gateway's release v0.40.0 holds it: 64 lowercase hexadecimal
# characters (§5.2, check 1); this folder names the answer of such a verifier to any other form `malformed`.
CALL_REF = hashlib.sha256(b"receipt-member vectors callRef 1").hexdigest()
CALL_REF_FORM = re.compile(r"[0-9a-f]{64}")
assert CALL_REF_FORM.fullmatch(CALL_REF) and CALL_REF.upper() != CALL_REF


def with_member(name: str, value: Any) -> Callable[[dict[str, Any]], None]:
    return lambda r: r.__setitem__(name, value)


def unchanged(_: dict[str, Any]) -> None:
    return None


def answers(known: str) -> dict[str, Any]:
    """The hand-written answers: the signature verifies; a verifier that holds the member to its form gives `known`; one
    that does not know the member tolerates it; and a preparation verifier reads the receipt as READING."""
    return {"signature": "verifies", "verifierThatKnowsTheMember": known,
            "verifierThatDoesNotKnowTheMember": "accepted", "preparationVerifier": READING}


MEMBERS: list[dict[str, Any]] = [
    {"member": "callRef", "directory": "call-ref", "vectors": [
        {"name": "present", "change": with_member("callRef", CALL_REF), "expected": answers("accepted")},
        {"name": "absent", "change": unchanged, "expected": answers("accepted")},
        # 64 hexadecimal characters, in upper case: not the form, by its case alone
        {"name": "malformed", "change": with_member("callRef", CALL_REF.upper()), "expected": answers("malformed")},
    ]},
]


# --- Writing and checking ------------------------------------------------------------------------------


def run(files: dict[str, bytes]) -> Any:
    return READER.verify(files["dialect.json"], files["case.json"], files["sources.json"], files["profiles.json"],
                         files["preparation.json"])


def vector_files(signed: dict[str, Any]) -> tuple[dict[str, bytes], Any]:
    """The receipt alone, and the files a preparation verifier is given, its preparation the reader's recomputation."""
    acquisitions = {"ticket": {"response": {"result": RESULT, "receipt": signed, "salts": {"args": SALT}}}}
    files = {
        "receipt.json": text(signed, 2, sort_keys=True),
        "dialect.json": text(DIALECT, 2),
        "case.json": text(CASE, 2),
        "sources.json": text(acquisitions, 1),
        "profiles.json": text([PROFILE], 2),
        "preparation.json": text({"verifiedAt": VERIFIED_AT}, 2),
    }
    first = run(files)
    assert first.answer.get("finding") == "preparation-differs", first.answer
    files["preparation.json"] = first.preparation
    return files, run(files)


def check_reading(name: str, result: Any, preparation: bytes, want: dict[str, Any]) -> None:
    assert "reading" in result.answer, (name, result.answer)
    assert READER.as_plain(result.answer["reading"]["facts"]) == want["facts"], (name, result.answer)
    document = json.loads(preparation)
    assert document["verifiedAt"] == VERIFIED_AT, name
    outcomes = {o["name"]: o for o in document["outcomes"]}
    assert sorted(outcomes) == sorted(want["outcomes"]), (name, outcomes)
    for source, outcome in want["outcomes"].items():
        assert (outcomes[source]["status"], outcomes[source]["reason"]) == (outcome["status"], outcome["reason"]), name
    assert outcomes["ticket"]["arguments"] == REQUEST, (name, outcomes["ticket"])
    assert [[c["sessionId"], c["callIndex"]] for c in document["cites"]] == want["cites"], (name, document["cites"])


def main(argv: list[str]) -> int:
    check = "--check" in argv
    rows: list[dict[str, Any]] = []
    written: dict[Path, bytes] = {}
    for member in MEMBERS:
        for vector in member["vectors"]:
            name = f"{member['directory']}-{vector['name']}"
            signed = receipt(vector["change"])
            expected = copy.deepcopy(vector["expected"])
            known = "accepted" if "callRef" not in signed or CALL_REF_FORM.fullmatch(signed["callRef"]) else "malformed"
            assert expected["verifierThatKnowsTheMember"] == known, name
            files, result = vector_files(signed)
            check_reading(name, result, files["preparation.json"], expected["preparationVerifier"])
            path = f"{member['directory']}/{vector['name']}"
            rows.append({"id": name, "member": member["member"], "path": path, "receiptKind": signed["kind"],
                         "files": {f: hashlib.sha256(b).hexdigest() for f, b in files.items()},
                         "expected": expected, "preparationDigest": result.digest})
            for f, b in files.items():
                written[OUT / path / f] = b
    manifest = {
        "status": "staged",
        "specVersion": "0.6.0",
        "companion": "spec/dialect.md §5.2",
        "verifiedAt": VERIFIED_AT,
        "signing": {"identity": "RFC 8032, section 7.1, TEST 1", "seed": SEED, "publicKey": PUBLIC, "keyId": KEY_ID,
                    "context": CONTEXT.decode("ascii")},
        "vectors": rows,
    }
    written[OUT / "manifest.json"] = text(manifest, 1)
    if check:
        differs = [str(p.relative_to(ROOT)) for p, b in written.items() if not p.is_file() or p.read_bytes() != b]
        for d in differs:
            print("differs:", d)
        return 1 if differs else 0
    for path, data in written.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    print(f"{len(rows)} vectors written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

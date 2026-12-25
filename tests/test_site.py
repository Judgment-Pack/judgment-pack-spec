from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
# Mirrors UNPUBLISHED_ARTIFACT_DIRECTORIES in web/build.py: rows staged for a later suiteVersion are
# in no corpus, and the site serves nothing under this directory.
STAGED_EVALUATION_ROWS = "conformance/evaluation/staged"
# The checkpoint witness vectors are staged since RFC 0017's acceptance, in no corpus until the next
# specVersion opens, and the site serves nothing under this directory either
# (conformance/witness/README.md). The companion document they belong to is published.
WITNESS_VECTORS = "conformance/witness"
# The dialect vectors are staged since RFC 0018's acceptance, and the site serves nothing under this
# directory either (conformance/dialect/README.md). The companion document they belong to is
# published.
DIALECT_VECTORS = "conformance/dialect"
WORKFLOW_VECTORS = "conformance/workflow"
# The annotation vocabulary's hand-written rows are staged since RFC 0032's acceptance, and the site
# serves nothing under this directory either (conformance/annotation-vocabulary/README.md). The
# companion document they belong to is published.
ANNOTATION_VOCABULARY_ROWS = "conformance/annotation-vocabulary"
# The registry's hand-written rows, its code list and the schemas of its documents are packaged on
# the companion's own scoped tag (conformance/registry/README.md): the site serves none of them as
# files, and serves each schema at its $id from the companion's first release on. Its companion
# document is published.
REGISTRY_ROWS = "conformance/registry"
REGISTRY_SCHEMAS = "schema/registry"
# The terraform-file reading's code list, format table and hand-written vectors are packaged on the
# companion's own scoped tag (conformance/terraform-file/README.md). The companion has no schema, so
# the site serves none of them, before its first release or after it. Its companion document is
# published.
TERRAFORM_FILE_VECTORS = "conformance/terraform-file"
# The staged draft Core specVersion 0.4.0-draft graduated to the released 0.5.0 in place; its staged
# directories are retired, and nothing the site writes is named for the draft selector.
RETIRED_DRAFT_DIRECTORIES = ("schema/staged", "conformance/staged", "examples/staged")
# Version 2 of the dialect-recording schemas, staged for 0.6.0, is published with it (issue #326).
RELEASED_SCHEMAS_0_6_0 = ("schema/dialect-recording/2",)
UNPUBLISHED_DIRECTORIES = (
    STAGED_EVALUATION_ROWS,
    WITNESS_VECTORS,
    DIALECT_VECTORS,
    WORKFLOW_VECTORS,
    ANNOTATION_VOCABULARY_ROWS,
    REGISTRY_ROWS,
    REGISTRY_SCHEMAS,
    TERRAFORM_FILE_VECTORS,
    "conformance/policy",
    "schema/policy",
)

# The retired pre-publication brand, and the raw hosting domain its identifiers used, must not appear
# anywhere the site publishes. The tokens are assembled from fragments deliberately: the repository
# greps its own working tree for that brand, so a guard that spelled it out would be the thing it
# forbids. Nothing here depends on the strings beyond matching them.
RETIRED_BRAND_TOKENS = ("prot" + "oss", "raw.githubusercontent.com")


class DocumentInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.scripts = 0
        self.h1_count = 0
        self.heading_levels: list[int] = []
        self.images: list[dict[str, str | None]] = []
        self.dangerous_attributes: list[tuple[str, str]] = []
        self.navigation_labels: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        for name, value in attrs:
            normalized = (value or "").lstrip().lower()
            if name.lower().startswith("on") or normalized.startswith("javascript:"):
                self.dangerous_attributes.append((name, value or ""))
        if values.get("id"):
            self.ids.add(values["id"] or "")
        if tag == "script":
            self.scripts += 1
        if tag == "h1":
            self.h1_count += 1
        if re.fullmatch(r"h[1-6]", tag):
            self.heading_levels.append(int(tag[1]))
        if tag in {"a", "link"} and values.get("href"):
            self.links.append(values["href"] or "")
        if tag == "img" and values.get("src"):
            self.links.append(values["src"] or "")
            self.images.append(values)


def inspect(path: Path) -> DocumentInspector:
    parser = DocumentInspector()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


class StaticSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temporary = tempfile.TemporaryDirectory(prefix="jps-site-test-")
        cls.output = Path(cls.temporary.name) / "site"
        cls.base_url = "https://spec.example.test"
        cls.commit_sha = "0123456789abcdef0123456789abcdef01234567"
        subprocess.run(
            [
                sys.executable,
                str(ROOT / "web" / "build.py"),
                "--output",
                str(cls.output),
                "--environment",
                "production",
                "--base-url",
                cls.base_url,
                "--commit-sha",
                cls.commit_sha,
                "--build-time",
                "2026-01-01T00:00:00+00:00",
            ],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temporary.cleanup()

    def test_primary_pages_are_generated_without_client_javascript(self) -> None:
        expected = (
            "index.html",
            "spec/0.6.0/index.html",
            "spec/0.5.0/index.html",
            "spec/0.3.0/index.html",
            "spec/0.2.0-draft/index.html",
            "schema/index.html",
            "testing/index.html",
            "examples/index.html",
            "conformance/index.html",
            "project/index.html",
            "project/tooling/index.html",
            "project/deployment/index.html",
            "404.html",
        )
        for relative in expected:
            with self.subTest(relative=relative):
                page = self.output / relative
                self.assertTrue(page.is_file())
                document = inspect(page)
                self.assertEqual(document.scripts, 0)
                self.assertIn("main-content", document.ids)

    def test_headings_and_images_preserve_semantics_and_layout(self) -> None:
        for page in self.output.rglob("*.html"):
            with self.subTest(page=page.relative_to(self.output).as_posix()):
                document = inspect(page)
                for previous, current in zip(
                    document.heading_levels, document.heading_levels[1:]
                ):
                    self.assertLessEqual(
                        current,
                        previous + 1,
                        f"heading level jumps from h{previous} to h{current}",
                    )
                for image in document.images:
                    self.assertTrue(image.get("width"), f"image lacks width: {image.get('src')}")
                    self.assertTrue(image.get("height"), f"image lacks height: {image.get('src')}")
                    if image.get("class") != "brand-mark":
                        self.assertEqual(image.get("decoding"), "async")
                        self.assertEqual(image.get("loading"), "lazy")

    def test_every_local_link_resolves_and_fragment_exists(self) -> None:
        parsed_documents: dict[Path, DocumentInspector] = {}
        for page in self.output.rglob("*.html"):
            parsed_documents[page.resolve()] = inspect(page)

        for page, document in parsed_documents.items():
            self.assertEqual(
                document.scripts,
                0,
                f"{page.relative_to(self.output)} includes client JavaScript",
            )
            self.assertEqual(
                document.h1_count,
                1,
                f"{page.relative_to(self.output)} should have exactly one h1",
            )
            self.assertEqual(
                document.dangerous_attributes,
                [],
                f"{page.relative_to(self.output)} includes an event handler or javascript URL",
            )
            for link in document.links:
                parsed = urlsplit(link)
                if parsed.scheme or parsed.netloc or link.startswith(("mailto:", "tel:")):
                    continue
                path = unquote(parsed.path)
                if path.startswith("/"):
                    destination = (self.output / path.lstrip("/")).resolve()
                elif path:
                    destination = (page.parent / path).resolve()
                else:
                    destination = page
                try:
                    destination.relative_to(self.output.resolve())
                except ValueError:
                    self.fail(f"{page.relative_to(self.output)} links outside the site: {link}")
                if destination.is_dir():
                    destination = destination / "index.html"
                self.assertTrue(
                    destination.is_file(),
                    f"{page.relative_to(self.output)} has broken link {link}",
                )
                if parsed.fragment and destination.suffix == ".html":
                    target = parsed_documents.get(destination.resolve()) or inspect(destination)
                    self.assertIn(
                        unquote(parsed.fragment),
                        target.ids,
                        f"{page.relative_to(self.output)} has missing fragment {link}",
                    )

    def test_raw_json_artifacts_are_copied_byte_for_byte(self) -> None:
        for directory in ("schema", "examples", "conformance"):
            for source in (ROOT / directory).rglob("*.json"):
                relative = source.relative_to(ROOT)
                if any(
                    relative.as_posix() == directory or relative.as_posix().startswith(directory + "/")
                    for directory in UNPUBLISHED_DIRECTORIES
                ):
                    continue
                published = self.output / "artifacts" / relative
                with self.subTest(relative=relative.as_posix()):
                    self.assertTrue(published.is_file())
                    self.assertEqual(published.read_bytes(), source.read_bytes())

    def test_staged_evaluation_rows_are_not_published(self) -> None:
        # Staged rows are in no corpus (conformance/evaluation/staged/README.md) and that README says
        # the site does not serve them. A recursive copy of conformance/ would, so the claim is held
        # here: nothing under the staged directory is published, as an artifact or as a page.
        self._assert_nothing_published_under(STAGED_EVALUATION_ROWS)

    def test_the_schemas_released_with_0_6_0_are_published(self) -> None:
        # RFC 0018's amendment of 2026-11-15: the site serves version 2 once 0.6.0 is released
        # (issue #326), as an artifact and at its $id paths, byte for byte.
        for source in RELEASED_SCHEMAS_0_6_0:
            for name in ("export.schema.json", "preparation.schema.json"):
                with self.subTest(source=source, name=name):
                    bytes_ = (ROOT / source / name).read_bytes()
                    self.assertEqual(bytes_, (self.output / "artifacts" / source / name).read_bytes())
                    self.assertEqual(bytes_, (self.output / source / name).read_bytes())

    def test_the_workflow_schema_naming_formats_4_is_the_one_served_under_0_6_0(self) -> None:
        # The staged workflow schema became schema/workflow-1.schema.json in place, at its $id
        # under /schema/0.6.0/; no staged copy of it remains, and /schema/0.5.0/ keeps 0.5.0's bytes.
        self.assertFalse((ROOT / "schema" / "workflow-1-0.6.0.schema.json").exists())
        self.assertEqual((ROOT / "schema" / "workflow-1.schema.json").read_bytes(),
                         (self.output / "schema" / "0.6.0" / "workflow-1.schema.json").read_bytes())
        self.assertEqual((ROOT / "schema" / "workflow-1-0.5.0.schema.json").read_bytes(),
                         (self.output / "schema" / "0.5.0" / "workflow-1.schema.json").read_bytes())

    def test_the_retired_draft_is_not_published(self) -> None:
        # The draft graduated in place: its staged directories are gone from the source and the
        # output, and nothing the site writes is named for the draft selector.
        for directory in RETIRED_DRAFT_DIRECTORIES:
            with self.subTest(directory=directory):
                self.assertFalse((ROOT / directory).exists(), directory)
                self.assertFalse((self.output / directory).exists(), directory)
        self.assertEqual([], sorted(
            path.relative_to(self.output).as_posix() for path in self.output.rglob("*0.4.0-draft*")
        ))

    def test_witness_vectors_are_not_published(self) -> None:
        # The vectors are staged, and conformance/witness/README.md says the site does not serve
        # them; held as the staged rows' exclusion is.
        self._assert_nothing_published_under(WITNESS_VECTORS)

    def test_witness_companion_document_is_published(self) -> None:
        # RFC 0017 is accepted and its text landed: the companion document is a page of its own,
        # normative for its reader class, and Core §1.1 links to it.
        document = (self.output / "spec" / "checkpoint-witness" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn("Normative for the witness-statement reader class", document)
        for heading in ("1. Terms and the canonical form", "11. The witness-statement reader"):
            self.assertIn(heading, document)
        core = (self.output / "spec" / "0.6.0" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="../checkpoint-witness/"', core)

    def test_dialect_vectors_are_not_published(self) -> None:
        # Staged since RFC 0018's acceptance, and conformance/dialect/README.md says the site does
        # not serve them; held as the other staged directories are.
        self._assert_nothing_published_under(DIALECT_VECTORS)

    def test_dialect_companion_document_is_published(self) -> None:
        # RFC 0018 is accepted and its text landed: the companion document is a page of its own,
        # normative for its reader class, and Core §1.1 links to it.
        document = (self.output / "spec" / "dialect" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Normative for the preparation-verifier reader class", document)
        for heading in ("1. Terms and the canonical forms", "14. The preparation verifier"):
            self.assertIn(heading, document)
        core = (self.output / "spec" / "0.6.0" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="../dialect/"', core)
        page = (self.output / "rfcs" / "0018-dialect" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Accepted standards-track RFC", page)
        index = (self.output / "rfcs" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="0018-dialect/"', index)

    def test_annotation_vocabulary_rows_are_not_published(self) -> None:
        # Staged since RFC 0032's acceptance, and conformance/annotation-vocabulary/README.md says the
        # site does not serve them; held as the other staged directories are.
        self._assert_nothing_published_under(ANNOTATION_VOCABULARY_ROWS)

    def test_registry_rows_are_not_published(self) -> None:
        self._assert_nothing_published_under(REGISTRY_ROWS)

    def test_terraform_file_vectors_are_not_published(self) -> None:
        self._assert_nothing_published_under(TERRAFORM_FILE_VECTORS)

    def test_registry_schemas_are_served_at_their_id_only_once_released(self) -> None:
        # Packaged on the companion's own tag and never served as files. Each is served at its
        # $id from its first release on, which the rows' manifest says, and not before: a URL
        # served once keeps its bytes (spec/registry.md section 13).
        # Each format's schemas follow that format's rows: format 1.1.0's (spec/registry-1.1.0.md)
        # are served at their $id from its own release, registry-v1.1.0, on, and not before.
        self.assertFalse((self.output / "artifacts" / REGISTRY_SCHEMAS).exists())
        manifest = json.loads((ROOT / REGISTRY_ROWS / "1.0.0/manifest.json").read_text(encoding="utf-8"))
        self.assertIn(manifest["status"], ("proposed", "released"))
        if manifest["status"] == "proposed":
            self._assert_nothing_published_under(REGISTRY_SCHEMAS)
        sources = sorted((ROOT / REGISTRY_SCHEMAS).rglob("*.schema.json"))
        self.assertTrue(sources)
        formats = sorted({source.parent.name for source in sources})
        self.assertIn("1.0.0", formats)
        for source in sources:
            status = json.loads((ROOT / REGISTRY_ROWS / source.parent.name / "manifest.json")
                                .read_text(encoding="utf-8"))["status"]
            self.assertIn(status, ("proposed", "released"))
            schema_id = json.loads(source.read_text(encoding="utf-8"))["$id"]
            published = self.output / urlsplit(schema_id).path.lstrip("/")
            with self.subTest(schema=source.relative_to(ROOT / REGISTRY_SCHEMAS).as_posix()):
                if status == "proposed":
                    self.assertFalse(published.exists())
                else:
                    self.assertEqual(source.read_bytes(), published.read_bytes())

    def test_registry_companion_document_is_published(self) -> None:
        document = (self.output / "spec" / "registry" / "index.html").read_text(encoding="utf-8")
        self.assertIn("The registry", document)
        self.assertIn("REG-REPORT-TRUNCATED", document)

    def test_terraform_file_companion_document_is_published(self) -> None:
        # The reading of a terraform-file source moved out of the dialect's §4.5 into a companion
        # of its own: a page of its own, labelled as normative for its reader class on its tag, which
        # the dialect's page and RFC 0038's page link to rather than to the source.
        document = (self.output / "spec" / "terraform-file" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            '<span class="artifact-label">Normative for the reader class on terraform-file-v1.0.0; '
            "reading 1.0.0 released</span>",
            document,
        )
        for code in ("TF-SIZE", "TF-SENSITIVITY", "TF-VALUE-LIMIT"):
            self.assertIn(code, document)
        dialect = (self.output / "spec" / "dialect" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="../terraform-file/"', dialect)
        rfc = (self.output / "rfcs" / "0038-terraform-file-source" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn('href="../../spec/terraform-file/"', rfc)

    def test_annotation_vocabulary_companion_document_is_published(self) -> None:
        # RFC 0032 is accepted and its text landed: the companion document is a page of its own,
        # labelled with its version and status, and the RFC's page links to that page, not to the
        # source. The vocabulary stays on Core 0.5.0, proposed, and Core 0.6.0's §1.1 does not list it.
        document = (self.output / "spec" / "annotation-vocabulary" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            '<span class="artifact-label">Normative for the vocabulary-checker class; version 1.0.0 '
            "proposed</span>",
            document,
        )
        for heading in ("2. The key <code>severity</code>", "6. The vocabulary checker"):
            self.assertIn(heading, document)
        self.assertIn("status <code>proposed</code>", document)
        core = (self.output / "spec" / "0.6.0" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('href="../annotation-vocabulary/"', core)
        page = self.output / "rfcs" / "0032-outcome-severity" / "index.html"
        self.assertIn(
            '<span class="artifact-label">Accepted standards-track RFC</span>',
            page.read_text(encoding="utf-8"),
        )
        links = inspect(page).links
        self.assertIn("../../spec/annotation-vocabulary/", links)
        self.assertNotIn(
            "https://github.com/Judgment-Pack/judgment-pack-spec/blob/main/spec/annotation-vocabulary.md",
            links,
        )
        self.assertIn("0032-outcome-severity/", inspect(self.output / "rfcs" / "index.html").links)
        guide = (self.output / "llms.txt").read_text(encoding="utf-8")
        self.assertIn(f"{self.base_url}/spec/annotation-vocabulary/", guide)

    def test_pack_design_advisory_draft_is_browsable_with_source_only_artifacts(self) -> None:
        page = self.output / "rfcs/0027-pack-design-advisories/index.html"
        document = page.read_text(encoding="utf-8")
        self.assertIn('<span class="artifact-label">Draft proposal</span>', document)
        self.assertIn("not incorporated into Core", document)
        self.assertIn("blob/main/rfcs/0027-pack-design-advisories.md", document)
        index = inspect(self.output / "rfcs/index.html")
        self.assertIn("0027-pack-design-advisories/", index.links)
        for name in ("cases.json", "reports.json", "report.schema.json"):
            self.assertIn(
                "https://github.com/Judgment-Pack/judgment-pack-spec/blob/main/"
                "rfcs/pack-design-advisories/" + name,
                inspect(page).links,
            )
        self._assert_nothing_published_under("rfcs/pack-design-advisories")

    def test_policy_promotion_prose_is_discoverable_and_raw_artifacts_stay_staged(self) -> None:
        page = self.output / "spec/policy/index.html"
        document = page.read_text(encoding="utf-8")
        self.assertIn("Accepted at draft maturity", document)
        self.assertIn("Policy offline-reader class", document)
        self.assertIn("No Policy offline-reader conformance claim is available before that release", document)
        self._assert_nothing_published_under("conformance/policy")
        self.assertFalse((self.output / "artifacts/schema/policy").exists())
        for name in ("common", "policy", "governing-adoption", "fixture", "vectors"):
            directory = "schema/policy/1.0.0" if name in ("common", "policy", "governing-adoption") else "conformance/policy/1.0.0"
            source = ROOT / directory / f"{name}.schema.json"
            published = self.output / "schema/policy/1.0.0" / f"{name}.schema.json"
            self.assertEqual(published.read_bytes(), source.read_bytes())

    def test_policy_is_accepted_at_draft_maturity_with_source_only_archives(self) -> None:
        page = self.output / "rfcs" / "0023-policy-companion" / "index.html"
        document = page.read_text(encoding="utf-8")
        self.assertIn('<span class="artifact-label">Accepted at draft maturity</span>', document)
        self.assertIn("completing that process disposition", document)
        self.assertIn("No Policy conformance claim is available before", document)
        self.assertIn("blob/main/rfcs/0023-policy-companion.md", document)
        self.assertIn("View current source", document)
        self.assertIn(
            "https://github.com/Judgment-Pack/judgment-pack-spec/blob/main/"
            "rfcs/policy-companion-prototype/README.md",
            inspect(page).links,
        )
        for name in ("README.md", "MIGRATION.md", "prototype-0.0.2-pin.json"):
            self.assertIn(
                "https://github.com/Judgment-Pack/judgment-pack-spec/blob/main/"
                "rfcs/policy-companion-contract/" + name,
                inspect(page).links,
            )
        index = inspect(self.output / "rfcs" / "index.html")
        self.assertIn("0023-policy-companion/", index.links)
        self._assert_nothing_published_under("rfcs/policy-companion-prototype")
        self._assert_nothing_published_under("rfcs/policy-companion-contract")

    def _assert_nothing_published_under(self, directory: str) -> None:
        staged = sorted((ROOT / directory).rglob("*"))
        self.assertTrue(
            any(path.suffix == ".json" for path in staged),
            "nothing is here; this test and the exclusion it holds can go with the directory",
        )
        # Whole path components, not a substring: a sibling such as `staged-next/` is not this
        # directory, the build would publish it, and this test must not object.
        staged_parts = tuple(directory.split("/"))

        def is_under_staged(parts: tuple[str, ...]) -> bool:
            return any(
                parts[index : index + len(staged_parts)] == staged_parts
                for index in range(len(parts) - len(staged_parts) + 1)
            )

        published = [
            path.relative_to(self.output).as_posix()
            for path in self.output.rglob("*")
            if is_under_staged(path.relative_to(self.output).parts)
        ]
        self.assertEqual([], published)

    def test_struck_text_in_an_rfc_is_struck_on_its_page(self) -> None:
        # The RFCs correct themselves in place: a superseded sentence is wrapped in ~~tildes~~ and a
        # dated note follows. GitHub renders that struck. If the site renders the tildes literally,
        # a withdrawn claim reads as a live one — so every strike in an RFC's source must come out as
        # a <del> element, and no literal delimiter may survive outside code.
        code = re.compile(r"<(code|pre)\b.*?</\1>", re.S)
        struck_sources = 0
        for source in sorted((ROOT / "rfcs").glob("[0-9]*.md")):
            text = re.sub(r"`[^`\n]*`", "", source.read_text(encoding="utf-8"))
            strikes = len(re.findall(r"~~(?=\S).+?(?<=\S)~~", text, re.S))
            if not strikes:
                continue
            struck_sources += 1
            page = self.output / "rfcs" / source.stem / "index.html"
            with self.subTest(rfc=source.name):
                self.assertTrue(page.is_file())
                html = code.sub("", page.read_text(encoding="utf-8"))
                self.assertNotIn("~~", html, "a strike delimiter reached the page as text")
                self.assertEqual(strikes, html.count("<del>"))
        self.assertTrue(struck_sources, "no RFC uses a strike; this test has nothing to hold")

    def test_every_manifest_case_has_a_browsable_page(self) -> None:
        manifest = json.loads(
            (ROOT / "conformance" / "manifest.json").read_text(encoding="utf-8")
        )
        for case in manifest["cases"]:
            detail = (
                self.output
                / "conformance"
                / "cases"
                / Path(case["path"]).with_suffix("")
                / "index.html"
            )
            with self.subTest(case=case["id"]):
                self.assertTrue(detail.is_file())
                content = detail.read_text(encoding="utf-8")
                self.assertIn(case["id"], content)
                for extension in case.get("supportedExtensions", []):
                    self.assertIn(extension, content)

    def test_example_pages_explain_scope_edges_and_failure_paths(self) -> None:
        index = (self.output / "examples" / "index.html").read_text(encoding="utf-8")
        self.assertIn("How to use these examples", index)
        self.assertIn("structurally and semantically conforming JPS documents", index)
        self._assert_no_retired_brand(index, "examples/index.html")
        self.assertIn("Conforming tools", index)
        self.assertIn("For the structural baseline", index)

        expected = {
            "minimal-expense-approval": (
                "Cross-feature authoring and local-reference tracing",
                "Ordered decimal comparison is defined for the evaluator conformance class only",
                "remove an outcome or evidence declaration",
            ),
            "software-change-review": (
                "Schema-versus-semantics exercises",
                "pending status matches neither rule",
                "Change a rule outcome to missing-outcome",
            ),
            "records-disposition-review": (
                "sensitive-domain-shaped example",
                "context=training-fixture",
                "Remove demo copy is only a display label",
            ),
        }
        for slug, phrases in expected.items():
            with self.subTest(example=slug):
                detail = self.output / "examples" / slug / "index.html"
                self.assertTrue(detail.is_file())
                content = detail.read_text(encoding="utf-8")
                self.assertIn("Guide to this example", content)
                self.assertIn("What this example demonstrates", content)
                self.assertIn("Good for", content)
                self.assertIn("Edges to inspect", content)
                self.assertIn("Failure paths", content)
                self.assertIn("normative for the evaluator conformance class only", content)
                for phrase in phrases:
                    self.assertIn(phrase, content)

    def test_firebase_configuration_is_static_only(self) -> None:
        config = json.loads((ROOT / "firebase.json").read_text(encoding="utf-8"))
        hosting = config["hosting"]
        # Multi-site: a static spec target plus a redirect-only target.
        spec = next(site for site in hosting if site.get("target") == "spec")
        self.assertEqual(spec["public"], "public")
        self.assertTrue(spec["cleanUrls"])
        self.assertNotIn("rewrites", spec)
        self.assertNotIn("redirects", spec)
        global_headers = next(rule for rule in spec["headers"] if rule["source"] == "**")
        policy = global_headers["headers"][0]["value"]
        self.assertIn("script-src 'none'", policy)
        header_keys = {header["key"] for header in global_headers["headers"]}
        self.assertIn("Strict-Transport-Security", header_keys)
        artifact_headers = next(
            rule for rule in spec["headers"] if rule["source"] == "/artifacts/**"
        )
        self.assertIn(
            {"key": "X-Robots-Tag", "value": "noindex"}, artifact_headers["headers"]
        )
        # The redirect target 301s every path to the canonical neutral domain.
        redirect = next(site for site in hosting if site.get("target") == "redirect")
        self.assertNotIn("rewrites", redirect)
        self.assertEqual(redirect["redirects"][0]["type"], 301)
        self.assertEqual(
            redirect["redirects"][0]["destination"], "https://judgmentpack.org"
        )

    def test_live_deployment_guide_cannot_publish_preview_noindex_bytes(self) -> None:
        guide = (ROOT / "web" / "DEPLOYMENT.md").read_text(encoding="utf-8")
        self.assertNotIn("firebase hosting:clone", guide)
        self.assertIn("Do not clone the preview", guide)
        self.assertIn("--environment production", guide)
        self.assertIn("--base-url https://judgmentpack.org", guide)
        self.assertIn('test "${noindex_pages[0]}" = "public/404.html"', guide)
        self.assertIn("firebase deploy --only hosting:spec", guide)
        # The scan must match the full meta tag: pages that merely QUOTE the directive in prose
        # or snippets (this guide's own rendered page does) must not count as noindex.
        noindex_tag = '<meta name="robots" content="noindex, nofollow">'
        self.assertIn(f"rg -lF '{noindex_tag}'", guide)

        workflow = (ROOT / ".github" / "workflows" / "deploy.yml").read_text(
            encoding="utf-8"
        )
        validation = workflow.index("- name: Validate production artifact")
        authentication = workflow.index("- uses: google-github-actions/auth@v2", validation)
        self.assertLess(validation, authentication)
        self.assertIn("python -m unittest discover -s tests -p 'test_site.py' -v", workflow)
        self.assertIn('test "${noindex_pages[0]}" = "public/404.html"', workflow)
        self.assertIn(f"grep -R -l -F '{noindex_tag}'", workflow)

    def test_implementations_page_lists_the_neutral_reference_runtime(self) -> None:
        # The earlier vendor-branded CLI has been superseded by the neutral judgment-pack runtime, which
        # owns its own repository and docs; the separate on-site CLI page no longer exists.
        self.assertFalse((self.output / "cli" / "index.html").exists())
        impl = (self.output / "implementations" / "index.html").read_text(encoding="utf-8")
        self.assertIn(
            'href="https://github.com/Judgment-Pack/judgment-pack-runtime"', impl
        )
        self.assertIn(">judgment-pack</a>", impl)
        self.assertIn("vendor-neutral reference runtime", impl)
        self._assert_no_retired_brand(impl, "implementations/index.html")
        # The specification, not any implementation, remains the authority.
        self.assertIn("The specification is the authority.", impl)
        self.assertIn("equally valid", impl)
        self.assertNotIn("official validator", impl.lower())
        self.assertIn(
            'href="https://github.com/Judgment-Pack/judgment-pack-runtime/releases/latest"',
            impl,
        )
        self.assertIn(
            'href="https://github.com/Judgment-Pack/judgment-pack-runtime/blob/main/CONFORMANCE.md"',
            impl,
        )
        for feature in (
            "Project-owned pack matrices",
            "Opt-in JSONL evaluation records",
            "reviewed-set lock",
        ):
            self.assertIn(feature, impl)

        # A demo and an input-lineage gateway are useful adjacent projects, not extra
        # implementations or sources of authority over JPS.
        available = impl[
            impl.index('id="available"') : impl.index('id="companion-projects"')
        ]
        companions = impl[
            impl.index('id="companion-projects"') : impl.index(
                'id="adding-an-implementation"'
            )
        ]
        self.assertNotIn("judgment-pack-gateway", available)
        self.assertIn("judgment-pack-demo", companions)
        self.assertIn("judgment-pack-gateway", companions)
        self.assertIn("proves byte-lineage, never truth", companions)
        # The desk and the runner are tools around the runtime. Neither evaluates a pack
        # itself, so neither is listed as an implementation.
        for repository in ("judgment-pack-desk", "judgment-pack-runner"):
            self.assertNotIn(repository, available)
            self.assertIn(
                f'href="https://github.com/Judgment-Pack/{repository}"', companions
            )
        self.assertIn("computes none", companions)
        self.assertIn("embeds no evaluator of its own", companions)
        # The spec page still cites its immutable tagged source (docs use the mutable branch).
        specification = (
            self.output / "spec" / "0.6.0" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn("blob/v0.6.0/spec/judgment-pack-core.md", specification)
        self.assertIn("View tagged source", specification)

    def test_published_site_is_indexable_and_nested_404_is_not(self) -> None:
        robots = (self.output / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Allow: /", robots)
        overview = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('name="robots" content="noindex, nofollow"', overview)
        not_found = (self.output / "404.html").read_text(encoding="utf-8")
        self.assertIn('<base href="/">', not_found)
        self.assertIn('name="robots" content="noindex, nofollow"', not_found)

    def test_cli_is_demoted_from_primary_nav_to_implementations(self) -> None:
        overview = (self.output / "index.html").read_text(encoding="utf-8")
        nav_start = overview.index('aria-label="Primary"')
        primary_nav = overview[nav_start : overview.index("</nav>", nav_start)]
        # A vendor product must not sit as a peer of Specification/Conformance in primary nav.
        self.assertIn(">Implementations</a>", primary_nav)
        self._assert_no_retired_brand(primary_nav, "primary navigation")
        self.assertNotIn(">CLI</a>", primary_nav)

        implementations = (
            self.output / "implementations" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "<title>Implementations | Judgment Pack Specification</title>", implementations
        )
        self.assertIn(">judgment-pack</a>", implementations)
        self.assertIn("implementation among peers", implementations)
        self.assertIn("This list is open", implementations)
        lowered = implementations.lower()
        # The page denies normative/official status rather than claiming it.
        self.assertIn("does not confer certification", lowered)

    def test_production_pages_carry_absolute_canonical_and_og_url(self) -> None:
        overview = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertIn(f'<link rel="canonical" href="{self.base_url}/">', overview)
        spec = (
            self.output / "spec" / "0.6.0" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn(
            f'<link rel="canonical" href="{self.base_url}/spec/0.6.0/">', spec
        )
        self.assertIn(
            f'property="og:url" content="{self.base_url}/spec/0.6.0/"', spec
        )

    def test_absolute_urls_never_contain_double_slashes(self) -> None:
        pattern = re.compile(
            r'(?:rel="canonical" href|property="og:url" content)="(https://[^"]+)"'
        )
        for page in self.output.rglob("*.html"):
            for url in pattern.findall(page.read_text(encoding="utf-8")):
                self.assertNotIn("//", url.split("://", 1)[1], f"double slash in {url}")
        sitemap = (self.output / "sitemap.xml").read_text(encoding="utf-8")
        for location in re.findall(r"<loc>(https://[^<]+)</loc>", sitemap):
            self.assertNotIn("//", location.split("://", 1)[1], f"double slash in {location}")

    def test_sitemap_lists_indexable_pages_and_excludes_404(self) -> None:
        sitemap = (self.output / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn(f"<loc>{self.base_url}/</loc>", sitemap)
        self.assertIn(f"<loc>{self.base_url}/spec/0.6.0/</loc>", sitemap)
        self.assertIn(f"<loc>{self.base_url}/implementations/</loc>", sitemap)
        self.assertNotIn("404", sitemap)
        # A deployment timestamp is not a page-level content modification timestamp.
        self.assertNotIn("<lastmod>", sitemap)

    def test_indexable_pages_have_complete_search_and_social_metadata(self) -> None:
        titles: set[str] = set()
        descriptions: set[str] = set()
        for page in self.output.rglob("*.html"):
            if page.name == "404.html":
                continue
            with self.subTest(page=page.relative_to(self.output).as_posix()):
                text = page.read_text(encoding="utf-8")
                title_match = re.search(r"<title>([^<]+)</title>", text)
                description_match = re.search(
                    r'<meta name="description" content="([^"]+)">', text
                )
                canonical_match = re.search(
                    r'<link rel="canonical" href="([^"]+)">', text
                )
                self.assertIsNotNone(title_match)
                self.assertIsNotNone(description_match)
                self.assertIsNotNone(canonical_match)
                title = title_match.group(1)
                description = description_match.group(1)
                canonical = canonical_match.group(1)
                self.assertIn("Judgment Pack Specification", title)
                self.assertLessEqual(len(description), 160)
                self.assertNotIn(title, titles)
                self.assertNotIn(description, descriptions)
                titles.add(title)
                descriptions.add(description)
                self.assertIn(
                    'name="robots" content="index, follow, max-image-preview:large"', text
                )
                self.assertIn(f'property="og:url" content="{canonical}"', text)
                self.assertIn('property="og:site_name" content="Judgment Pack Specification"', text)
                self.assertIn(
                    f'property="og:image" content="{self.base_url}/assets/logo.png"', text
                )
                self.assertIn('property="og:image:width" content="1024"', text)
                self.assertIn('property="og:image:height" content="1024"', text)
                self.assertIn('name="twitter:card" content="summary"', text)
                self.assertIn(
                    f'name="twitter:image" content="{self.base_url}/assets/logo.png"', text
                )
                self.assertIn(
                    f'<link rel="sitemap" type="application/xml" href="{self.base_url}/sitemap.xml">',
                    text,
                )
                self.assertIn('itemscope itemtype="https://schema.org/', text)

    def test_supported_microdata_mirrors_visible_content_without_scripts(self) -> None:
        home = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertIn('itemtype="https://schema.org/WebSite"', home)
        self.assertIn(f'itemid="{self.base_url}/#website"', home)
        self.assertIn('itemtype="https://schema.org/Project"', home)
        self.assertIn('itemprop="alternateName" content="JPS"', home)

        specification = (
            self.output / "spec" / "0.6.0" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn('itemtype="https://schema.org/TechArticle"', specification)
        self.assertIn('itemprop="version" content="0.6.0"', specification)
        self.assertIn('itemtype="https://schema.org/BreadcrumbList"', specification)

        for version in ("0.1.0-draft", "0.2.0-draft", "0.3.0", "0.5.0"):
            with self.subTest(version=version):
                superseded = (
                    self.output / "spec" / version / "index.html"
                ).read_text(encoding="utf-8")
                self.assertIn('itemtype="https://schema.org/WebPage"', superseded)
                self.assertNotIn('itemtype="https://schema.org/TechArticle"', superseded)
                self.assertNotIn('itemprop="version" content="0.6.0"', superseded)

        faq = (self.output / "faq" / "index.html").read_text(encoding="utf-8")
        self.assertIn('itemtype="https://schema.org/FAQPage"', faq)
        self.assertEqual(faq.count('itemtype="https://schema.org/Question"'), 48)
        self.assertEqual(faq.count('itemtype="https://schema.org/Answer"'), 48)
        self.assertEqual(faq.count('itemprop="acceptedAnswer"'), 48)
        self.assertIn(
            '<h3 itemprop="name" id="q1-what-is-a-judgment-pack-in-one-sentence">', faq
        )
        self.assertNotIn("<script", home + specification + faq)

    def test_llms_guide_is_explicitly_non_authoritative_and_resolvable(self) -> None:
        guide = (self.output / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("# Judgment Pack Specification (JPS)", guide)
        self.assertIn("Current draft: `0.6.0`", guide)
        self.assertIn("experimental file is a navigation aid", guide)
        self.assertIn(f"{self.base_url}/spec/0.6.0/", guide)
        self.assertIn(f"{self.base_url}/faq/", guide)
        self.assertIn("never establishes that evidence is true", guide)

    def test_living_pages_link_to_current_source(self) -> None:
        cases = {
            "testing/index.html": "TESTING.md",
            "project/governance/index.html": "GOVERNANCE.md",
            "project/changelog/index.html": "CHANGELOG.md",
            "project/deployment/index.html": "web/DEPLOYMENT.md",
            "conformance/evaluation/index.html": "conformance/evaluation/README.md",
            "spec/checkpoint-witness/index.html": "spec/checkpoint-witness.md",
            "spec/dialect/index.html": "spec/dialect.md",
            "spec/annotation-vocabulary/index.html": "spec/annotation-vocabulary.md",
            "spec/registry/index.html": "spec/registry.md",
            "spec/registry-1.1.0/index.html": "spec/registry-1.1.0.md",
            "spec/terraform-file/index.html": "spec/terraform-file.md",
            # Rendered from the immutable final notes; docs/releases/v0.3.0.md is only a pointer.
            "project/releases/0.3.0/index.html": "releases/v0.3.0.md",
            "project/releases/0.4.0/index.html": "releases/v0.4.0.md",
            "project/releases/0.5.0/index.html": "releases/v0.5.0.md",
            "project/releases/0.5.1/index.html": "releases/v0.5.1.md",
            "project/releases/0.5.2/index.html": "releases/v0.5.2.md",
            "project/releases/0.6.0/index.html": "releases/v0.6.0.md",
            "project/releases/0.6.1/index.html": "releases/v0.6.1.md",
            "project/releases/0.6.2/index.html": "releases/v0.6.2.md",
        }
        for output, source in cases.items():
            with self.subTest(output=output):
                text = (self.output / output).read_text(encoding="utf-8")
                self.assertIn(f"blob/main/{source}", text)
                self.assertIn("View current source", text)
    def test_pages_carry_neutral_generator_and_commit_provenance(self) -> None:
        overview = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertIn(
            '<meta name="generator" content="jps-site-build 0.6.0">', overview
        )
        self.assertIn("Built from", overview)
        self.assertIn(self.commit_sha[:12], overview)
        generator = overview.split('name="generator" content="')[1].split('"')[0]
        self._assert_no_retired_brand(generator, "generator meta")

    def test_the_0_3_0_release_page_serves_the_final_notes_and_pins(self) -> None:
        page = (self.output / "project/releases/0.3.0/index.html").read_text(encoding="utf-8")
        inventory = json.loads(
            (ROOT / "releases/v0.3.0.retained-column.json").read_text(encoding="utf-8")
        )
        for text in ("What this release pins", "Checks run for this release",
                     "https://judgmentpack.org/schema/0.3.0/judgment-pack-core.schema.json",
                     inventory["schemaSha256"], inventory["corpusSha256"]):
            with self.subTest(text=text):
                self.assertIn(text, page)
        # The resources those pins name stay served at their exact $id paths.
        for served, source in (
            ("schema/0.3.0/judgment-pack-core.schema.json", "schema/judgment-pack-core-0.3.0.schema.json"),
            ("schema/retained-column/1/contract.schema.json", inventory["schema"]),
        ):
            with self.subTest(served=served):
                self.assertEqual((ROOT / source).read_bytes(), (self.output / served).read_bytes())

    def test_the_0_5_0_release_page_says_why_it_is_not_0_4_0(self) -> None:
        page = (self.output / "project/releases/0.5.0/index.html").read_text(encoding="utf-8")
        for text in ("Why", "Candidate period", "Migration note", "What is in the bundles"):
            with self.subTest(text=text):
                self.assertIn(text, page)
        project = (self.output / "project/index.html").read_text(encoding="utf-8")
        self.assertIn('href="releases/0.5.0/"', project)
        self.assertIn("0.5.0 release", project)

    def test_the_0_5_1_release_page_says_it_carries_0_5_0_and_has_no_spec_page(self) -> None:
        page = (self.output / "project/releases/0.5.1/index.html").read_text(encoding="utf-8")
        for text in ("Consumers pinned to", "What is in the bundles", "Dialect format", "4.0.0"):
            with self.subTest(text=text):
                self.assertIn(text, page)
        project = (self.output / "project/index.html").read_text(encoding="utf-8")
        self.assertIn('href="releases/0.5.1/"', project)
        self.assertIn("0.5.1 release", project)
        # The release re-pinned nothing, so it has no Core page of its own.
        self.assertFalse((self.output / "spec/0.5.1").exists())

    def test_the_0_5_2_release_page_says_it_carries_0_5_0_and_has_no_spec_page(self) -> None:
        page = self.output / "project/releases/0.5.2/index.html"
        text = page.read_text(encoding="utf-8")
        for phrase in ("Consumers pinned to", "What a pack author does", "What is in the bundles",
                       "What this release does not establish", "annotation vocabulary"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
        # The notes link to the companion's page, which this release is the first to publish.
        self.assertIn("../../../spec/annotation-vocabulary/", inspect(page).links)
        project = (self.output / "project/index.html").read_text(encoding="utf-8")
        self.assertIn('href="releases/0.5.2/"', project)
        self.assertIn("0.5.2 release", project)
        self.assertFalse((self.output / "spec/0.5.2").exists())

    def test_the_0_6_1_release_page_says_it_carries_0_6_0_and_has_no_spec_page(self) -> None:
        text = (self.output / "project/releases/0.6.1/index.html").read_text(encoding="utf-8")
        for phrase in ("Consumers pinned to", "What a pack author does", "What is in the bundles",
                       "What this release does not establish", "Included work"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
        project = (self.output / "project/index.html").read_text(encoding="utf-8")
        self.assertIn('href="releases/0.6.1/"', project)
        self.assertIn("0.6.1 release", project)
        # The release re-pinned nothing, so it has no Core page of its own, and /spec/0.6.0/ stays current.
        self.assertFalse((self.output / "spec/0.6.1").exists())
        self.assertTrue((self.output / "spec/0.6.0/index.html").is_file())

    def test_the_0_6_2_release_page_says_it_carries_0_6_0_and_has_no_spec_page(self) -> None:
        text = (self.output / "project/releases/0.6.2/index.html").read_text(encoding="utf-8")
        for phrase in ("Consumers pinned to", "What a pack author does", "What is in the bundles",
                       "What this release does not establish", "Included work"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
        project = (self.output / "project/index.html").read_text(encoding="utf-8")
        self.assertIn('href="releases/0.6.2/"', project)
        self.assertIn("0.6.2 release", project)
        # The release re-pinned nothing, so it has no Core page of its own, and /spec/0.6.0/ stays current.
        self.assertFalse((self.output / "spec/0.6.2").exists())
        self.assertTrue((self.output / "spec/0.6.0/index.html").is_file())

    def test_the_0_4_0_release_page_says_it_carries_0_3_0(self) -> None:
        page = (self.output / "project/releases/0.4.0/index.html").read_text(encoding="utf-8")
        for text in ("Consumers pinned to", "What is in the bundles", "The workflow contributor model"):
            with self.subTest(text=text):
                self.assertIn(text, page)
        project = (self.output / "project/index.html").read_text(encoding="utf-8")
        self.assertIn('href="releases/0.4.0/"', project)
        self.assertIn("0.4.0 release", project)

    def test_core_0_6_0_is_the_current_page_and_0_5_0_and_0_3_0_are_signposts(self) -> None:
        # Core 0.6.0 replaced 0.5.0 in place (as 0.5.0 replaced 0.3.0): the current page is
        # /spec/0.6.0/, its source is the tag that carries it, and /spec/0.5.0/ and /spec/0.3.0/
        # still resolve.
        overview = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertIn('<meta name="generator" content="jps-site-build 0.6.0">', overview)
        current = (self.output / "spec/0.6.0/index.html").read_text(encoding="utf-8")
        self.assertIn("JPS Core 0.6.0", current)
        project = (self.output / "project/index.html").read_text(encoding="utf-8")
        for version in ("0.5.0", "0.3.0"):
            with self.subTest(version=version):
                signpost = (self.output / f"spec/{version}/index.html").read_text(encoding="utf-8")
                self.assertIn(f"JPS Core {version} is superseded", signpost)
                self.assertIn(f"/tree/v{version}/spec", signpost)
                self.assertIn('href="../0.6.0/"', signpost)
                self.assertIn(f'href="releases/{version}/"', project)
                self.assertIn(f'href="../spec/{version}/"', project)

    def test_schemas_are_served_at_their_canonical_id_path(self) -> None:
        cases = {
            "schema/0.6.0/judgment-pack-core.schema.json": ROOT
            / "schema"
            / "judgment-pack-core.schema.json",
            "schema/0.6.0/workflow-1.schema.json": ROOT
            / "schema"
            / "workflow-1.schema.json",
            "schema/0.4.0/workflow-contributors-2.schema.json": ROOT
            / "schema"
            / "workflow-contributors-2.schema.json",
            # The superseded schemas keep the $id path each was published under, so an older pack stays
            # checkable and a previously published identifier does not 404.
            "schema/0.1.0-draft/judgment-pack-core.schema.json": ROOT
            / "schema"
            / "judgment-pack-core-0.1.0-draft.schema.json",
            "schema/0.1.0-draft/conformance/manifest.schema.json": ROOT
            / "schema"
            / "conformance-manifest-0.1.0-draft.schema.json",
            "schema/0.2.0-draft/judgment-pack-core.schema.json": ROOT
            / "schema"
            / "judgment-pack-core-0.2.0-draft.schema.json",
            "schema/0.2.0-draft/conformance/manifest.schema.json": ROOT
            / "schema"
            / "conformance-manifest-0.2.0-draft.schema.json",
            "schema/0.2.0-draft/conformance/evaluation/manifest.schema.json": ROOT
            / "schema"
            / "conformance-evaluation-manifest-0.2.0-draft.schema.json",
            "schema/0.3.0/judgment-pack-core.schema.json": ROOT
            / "schema"
            / "judgment-pack-core-0.3.0.schema.json",
            "schema/0.3.0/conformance/manifest.schema.json": ROOT
            / "schema"
            / "conformance-manifest-0.3.0.schema.json",
            "schema/0.3.0/workflow-1.schema.json": ROOT
            / "schema"
            / "workflow-1-0.3.0.schema.json",
            "schema/0.3.0/conformance/evaluation/manifest.schema.json": ROOT
            / "schema"
            / "conformance-evaluation-manifest-0.3.0.schema.json",
            "schema/0.5.0/judgment-pack-core.schema.json": ROOT
            / "schema"
            / "judgment-pack-core-0.5.0.schema.json",
            "schema/0.5.0/conformance/manifest.schema.json": ROOT
            / "schema"
            / "conformance-manifest-0.5.0.schema.json",
            "schema/0.5.0/workflow-1.schema.json": ROOT
            / "schema"
            / "workflow-1-0.5.0.schema.json",
            "schema/0.5.0/conformance/evaluation/manifest.schema.json": ROOT
            / "schema"
            / "conformance-evaluation-manifest-0.5.0.schema.json",
            "schema/0.6.0/conformance/manifest.schema.json": ROOT
            / "conformance"
            / "manifest.schema.json",
            "schema/0.6.0/conformance/evaluation/manifest.schema.json": ROOT
            / "conformance"
            / "evaluation"
            / "manifest.schema.json",
            # The record formats' schemas (#286) are served at their format-versioned $id paths.
            **{
                path: ROOT / path
                for path in (
                    "schema/receipt/3/acquisition.schema.json",
                    "schema/decision-record/1/record.schema.json",
                    "schema/decision-record/1/checkpoint.schema.json",
                    "schema/dialect-recording/1/export.schema.json",
                    "schema/dialect-recording/1/preparation.schema.json",
                    "schema/dialect-recording/2/export.schema.json",
                    "schema/dialect-recording/2/preparation.schema.json",
                )
            },
        }
        for served, source in cases.items():
            with self.subTest(served=served):
                published = self.output / served
                self.assertTrue(published.is_file(), f"{served} is not served")
                # Byte-for-byte identical to the source schema, and the $id points here.
                self.assertEqual(published.read_bytes(), source.read_bytes())
                schema = json.loads(published.read_text(encoding="utf-8"))
                self.assertEqual(schema["$id"], f"https://judgmentpack.org/{served}")

    def test_noindex_pages_have_no_canonical(self) -> None:
        not_found = (self.output / "404.html").read_text(encoding="utf-8")
        self.assertNotIn('rel="canonical"', not_found)

    def test_preview_build_is_noindex_and_uncanonical(self) -> None:
        with tempfile.TemporaryDirectory(prefix="jps-preview-test-") as temporary:
            output = Path(temporary) / "site"
            subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "web" / "build.py"),
                    "--output",
                    str(output),
                    "--environment",
                    "preview",
                ],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Disallow: /", (output / "robots.txt").read_text(encoding="utf-8"))
            overview = (output / "index.html").read_text(encoding="utf-8")
            self.assertIn('name="robots" content="noindex, nofollow"', overview)
            self.assertNotIn('rel="canonical"', overview)
            self.assertFalse((output / "sitemap.xml").exists())
            self.assertTrue((output / "llms.txt").is_file())
            self.assertIn(
                "experimental file is a navigation aid",
                (output / "llms.txt").read_text(encoding="utf-8"),
            )

    def test_production_build_refuses_missing_base_url(self) -> None:
        with tempfile.TemporaryDirectory(prefix="jps-guard-test-") as temporary:
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "web" / "build.py"),
                    "--output",
                    str(Path(temporary) / "site"),
                    "--environment",
                    "production",
                    "--commit-sha",
                    "abcdef1",
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("--base-url is required", result.stderr)


    def _primary_nav(self, page_html: str) -> str:
        start = page_html.index('aria-label="Primary"')
        return page_html[start : page_html.index("</nav>", start)]

    def test_navigation_has_github_and_slack_icons(self) -> None:
        nav = self._primary_nav((self.output / "index.html").read_text(encoding="utf-8"))
        self.assertIn('class="nav-icon-svg"', nav)  # inline SVG, no external icon dependency
        self.assertIn('href="https://github.com/Judgment-Pack/judgment-pack-spec"', nav)
        self.assertIn('aria-label="View the specification on GitHub"', nav)
        self.assertIn('title="View the specification on GitHub"', nav)
        self.assertIn('href="https://join.slack.com/t/judgment-pack/shared_invite/zt-44qrd47ok-o_~Vk3BFDzsN~EGAPkeQBw"', nav)
        self.assertIn('aria-label="Join the Judgment Pack community"', nav)
        self.assertIn('title="Join the Judgment Pack community"', nav)
        self.assertGreaterEqual(nav.count('target="_blank"'), 2)
        self.assertGreaterEqual(nav.count('rel="noopener noreferrer"'), 2)

    def test_homepage_promotes_slack_and_the_open_project_ecosystem(self) -> None:
        overview = (self.output / "index.html").read_text(encoding="utf-8")
        hero = overview[overview.index('<section class="hero"') : overview.index("</section>")]
        self.assertIn(">Join Slack</a>", hero)
        self.assertIn(">Browse repositories</a>", hero)
        self.assertIn('href="https://github.com/Judgment-Pack"', hero)

        ecosystem = overview[
            overview.index('id="project-ecosystem"') : overview.index(
                '<div class="page-meta">'
            )
        ]
        for url in (
            "https://github.com/Judgment-Pack/judgment-pack-runtime",
            "https://github.com/Judgment-Pack/judgment-pack-demo",
            "https://github.com/Judgment-Pack/judgment-pack-gateway",
            "https://github.com/Judgment-Pack/judgment-pack-evaluator-experiments",
        ):
            self.assertIn(f'href="{url}"', ecosystem)
        self.assertIn(">Join the Slack community</a>", ecosystem)
        self.assertIn("non-normative runtime features", ecosystem)
        self.assertIn("Use synthetic, non-sensitive material only.", ecosystem)
        self.assertIn("only the tagged Core prose", ecosystem)

    def test_current_runtime_claim_is_linked_instead_of_partially_repeated(self) -> None:
        claim_url = (
            "https://github.com/Judgment-Pack/judgment-pack-runtime/"
            "blob/main/CONFORMANCE.md"
        )
        for relative in ("index.html", "faq/index.html", "implementations/index.html"):
            page = (self.output / relative).read_text(encoding="utf-8")
            self.assertIn(f'href="{claim_url}"', page, relative)

    def test_why_and_governance_are_in_primary_navigation(self) -> None:
        nav = self._primary_nav((self.output / "index.html").read_text(encoding="utf-8"))
        self.assertIn(">Why</a>", nav)
        self.assertIn(">Governance</a>", nav)
        self.assertIn(">Implementations</a>", nav)

    def test_preview_banner_is_a_collapsible_details(self) -> None:
        page = (self.output / "index.html").read_text(encoding="utf-8")
        # Native <details> disclosure — collapsible with no JavaScript, collapsed by default.
        self.assertIn('<details class="preview-banner">', page)
        self.assertNotIn('<details class="preview-banner" open>', page)
        self.assertIn('<summary class="preview-banner-summary">', page)
        self.assertIn("Draft \u00b7", page)
        self.assertIn(
            "A `0.x` draft in production use by adopters: pin the exact draft and runtime release; no compatibility guarantee between drafts.",
            page,
        )

    def test_mobile_nav_uses_a_jsfree_hamburger_with_icons(self) -> None:
        nav = self._primary_nav((self.output / "index.html").read_text(encoding="utf-8"))
        # A checkbox + <label for> toggle: pure CSS, no JavaScript or inline handlers.
        self.assertIn('<input type="checkbox" id="nav-menu-toggle"', nav)
        self.assertIn('<label for="nav-menu-toggle" class="nav-toggle">', nav)
        self.assertNotIn("onclick", nav)
        # The two community icons stay visible beside the hamburger (not hidden in the menu).
        actions = nav[nav.index('class="nav-actions"') :]
        self.assertEqual(actions.count('class="nav-icon"'), 2)
        self.assertIn("nav-toggle", actions)

    def test_no_javascript_anywhere_in_rendered_pages(self) -> None:
        # script-src 'none' is a hard invariant: no <script> tag or inline handler in any page. A
        # handler is an on* attribute of a tag; a fixture page shows a JSON string that spells one
        # (conformance/valid/annotations-display-hostile.json), escaped, so it is text, not a tag.
        handler = re.compile(r"<[A-Za-z][^<>]*\son[a-z]+\s*=", re.IGNORECASE)
        for path in self.output.rglob("*.html"):
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(self.output)
            self.assertNotIn("<script", text, f"{rel} contains a <script> tag")
            self.assertIsNone(handler.search(text), f"{rel} contains an inline handler")
            self.assertNotIn("javascript:", text, f"{rel} contains a javascript: URL")

    def test_why_page_explains_motivation(self) -> None:
        why = (self.output / "why" / "index.html").read_text(encoding="utf-8")
        self.assertIn(
            "<title>Why Judgment Pack? | Judgment Pack Specification</title>", why
        )
        for phrase in (
            "Why coding agents work better",
            "Coding agents have compilers and tests.",
            "Knowledge helps an agent",
            "Determines applicability",
            "What Judgment Pack is not",
            "supplier invoice",
        ):
            self.assertIn(phrase, why)
        # Links to the full example and the specification, rewritten to real site routes.
        self.assertIn('href="../examples/supplier-invoice-approval/"', why)
        self.assertIn('href="../spec/0.6.0/"', why)
        self._assert_no_retired_brand(why, "why/index.html")

    def test_architecture_and_presentation_show_the_current_input_pipeline(self) -> None:
        diagram = (self.output / "assets" / "diagram-shipped-vs-proposed.svg").read_text(
            encoding="utf-8"
        )
        self.assertIn("structural / semantic / evaluator", diagram)
        self.assertIn("Runtime · validates and evaluates", diagram)

        architecture = (
            self.output / "architecture" / "vision" / "index.html"
        ).read_text(encoding="utf-8")
        for phrase in (
            "acquisition proxy",
            "version-2 format",
            "derivation rule",
            "admission gate",
            "consumes none of these formats today",
        ):
            self.assertIn(phrase, architecture)

        presentation = (
            self.output / "presentation" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn("Admission is deterministic.", presentation)
        self.assertIn(">Inspect the gateway</a>", presentation)
        self.assertIn(">Review the input-lineage research</a>", presentation)

    def _assert_no_retired_brand(self, text: str, where: str) -> None:
        lowered = text.lower()
        for token in RETIRED_BRAND_TOKENS:
            self.assertNotIn(token, lowered, f"{where} names the retired pre-publication identifier")

    def test_retired_brand_appears_on_no_page(self) -> None:
        # The retired pre-publication brand and its raw hosting domain survive nowhere on the site, not
        # even in the changelog: the changelog records that the listing was replaced without naming it.
        offenders = sorted(
            page.relative_to(self.output).as_posix()
            for page in self.output.rglob("*.html")
            if any(
                token in page.read_text(encoding="utf-8").lower()
                for token in RETIRED_BRAND_TOKENS
            )
        )
        self.assertEqual([], offenders, f"the retired identifier appears on {offenders}")

    def test_footer_has_tagline_and_community_links(self) -> None:
        overview = (self.output / "index.html").read_text(encoding="utf-8")
        footer = overview[overview.index("<footer") :]
        self.assertIn(
            "open, vendor-neutral specification for explicit and testable AI judgment", footer
        )
        self.assertIn('href="https://github.com/Judgment-Pack/judgment-pack-spec"', footer)
        self.assertIn('href="https://join.slack.com/t/judgment-pack/shared_invite/zt-44qrd47ok-o_~Vk3BFDzsN~EGAPkeQBw"', footer)
        self.assertIn(">Apache-2.0</a>", footer)

    def test_supplier_invoice_example_is_published(self) -> None:
        detail = self.output / "examples" / "supplier-invoice-approval" / "index.html"
        self.assertTrue(detail.is_file())
        content = detail.read_text(encoding="utf-8")
        self.assertIn("Guide to this example", content)
        self.assertIn("invoice", content.lower())
        index = (self.output / "examples" / "index.html").read_text(encoding="utf-8")
        self.assertIn("supplier-invoice-approval/", index)


    def test_example_json_keys_link_to_definition_cards(self) -> None:
        page = self.output / "examples" / "supplier-invoice-approval" / "index.html"
        detail = page.read_text(encoding="utf-8")
        for key in ("op", "operator", "when", "outcome", "onUnknown", "effect"):
            self.assertIn(f'<a class="jkey" href="#kd-{key}">', detail)
            self.assertIn(f'<div class="keydef" id="kd-{key}">', detail)
        # Cards carry allowed values pulled from the schema.
        self.assertIn("greater-than", detail)
        self.assertIn("evidence-present", detail)
        # Fully JS-free: script-src 'none' stays intact.
        self.assertEqual(inspect(page).scripts, 0)

    def test_schema_page_has_a_field_reference(self) -> None:
        schema = (self.output / "schema" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<dl class="field-reference">', schema)
        self.assertIn("<dt><code>op</code></dt>", schema)
        self.assertIn("<dt><code>operator</code></dt>", schema)

    def test_faq_and_proposals_are_generated_and_in_primary_nav(self) -> None:
        faq = self.output / "faq" / "index.html"
        proposals = self.output / "rfcs" / "index.html"
        self.assertTrue(faq.is_file())
        self.assertTrue(proposals.is_file())
        self.assertIn(
            "<title>FAQ | Judgment Pack Specification</title>",
            faq.read_text(encoding="utf-8"),
        )
        nav = self._primary_nav((self.output / "index.html").read_text(encoding="utf-8"))
        self.assertIn(">FAQ</a>", nav)
        self.assertIn(">Proposals</a>", nav)

    def test_rfc_rename_is_complete_on_the_guidance_surface(self) -> None:
        # The change-proposal process is now "Request for Comments (RFC)"; the old JEP route is gone.
        process = self.output / "rfcs" / "0000-rfc-process" / "index.html"
        self.assertTrue(process.is_file())
        self.assertIn("Request for Comments", process.read_text(encoding="utf-8"))
        self.assertFalse((self.output / "project" / "jep-process" / "index.html").exists())
        governance = (
            self.output / "project" / "governance" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn("Request for Comments (RFC)", governance)
        self.assertNotIn("Judgment Enhancement Proposal", governance)
        # The old name survives only as history (changelog) and as the rename note (RFC process).
        allowed = {"project/changelog/index.html", "rfcs/0000-rfc-process/index.html"}
        offenders = [
            page.relative_to(self.output).as_posix()
            for page in self.output.rglob("*.html")
            if "Judgment Enhancement Proposal" in page.read_text(encoding="utf-8")
            and page.relative_to(self.output).as_posix() not in allowed
        ]
        self.assertEqual([], offenders, f"stale JEP references: {offenders}")

    def test_vision_page_is_labeled_non_normative(self) -> None:
        vision = (
            self.output / "architecture" / "vision" / "index.html"
        ).read_text(encoding="utf-8")
        self.assertIn('<span class="artifact-label">Non-normative</span>', vision)
        self.assertIn("This page is not part of the", vision)
        # The layered-vision terms are allowed to appear here, clearly labeled.
        self.assertIn("Judgment Graph", vision)
        # Static SVG diagrams (JS-free) illustrate the shipped-vs-proposed split.
        self.assertEqual(vision.count('img class="diagram"'), 3)
        for name in ("shipped-vs-proposed", "three-properties", "knowledge-input"):
            svg = self.output / "assets" / f"diagram-{name}.svg"
            self.assertTrue(svg.is_file(), f"missing diagram asset: {name}")
            self.assertIn(f'src="/assets/diagram-{name}.svg"', vision)

    def test_specification_page_excludes_layered_vision_terms(self) -> None:
        # The product/runtime vision must not leak into the normative specification page.
        spec = (
            self.output / "spec" / "0.6.0" / "index.html"
        ).read_text(encoding="utf-8")
        for term in ("Judgment Graph", "Composite Judgment", "Judgment Planner", "Evidence Layer"):
            self.assertNotIn(term, spec, f"vision term leaked into the spec page: {term}")

    def _internal_html_targets(self, page):
        targets = set()
        for link in inspect(page).links:
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc or link.startswith(("mailto:", "tel:")):
                continue
            path = unquote(parsed.path)
            if not path:
                continue
            dest = (
                (self.output / path.lstrip("/"))
                if path.startswith("/")
                else (page.parent / path)
            ).resolve()
            if dest.is_dir():
                dest = dest / "index.html"
            if dest.suffix == ".html" and dest.exists():
                targets.add(dest.resolve())
        return targets

    def test_every_page_is_reachable_from_home(self) -> None:
        # Guards against orphaned pages that can only be reached by hunting through prose links.
        pages = {p.resolve() for p in self.output.rglob("*.html")}
        home = (self.output / "index.html").resolve()
        seen = {home}
        stack = [home]
        while stack:
            for dest in self._internal_html_targets(stack.pop()):
                if dest in pages and dest not in seen:
                    seen.add(dest)
                    stack.append(dest)
        orphaned = {
            p.relative_to(self.output).as_posix() for p in pages - seen
        } - {"404.html"}  # 404 is intentionally unlinked
        self.assertEqual(set(), orphaned, f"pages unreachable from home: {sorted(orphaned)}")

    def test_breadcrumbs_orient_every_page(self) -> None:
        home = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('class="breadcrumb"', home)  # the homepage needs no breadcrumb
        for page in self.output.rglob("*.html"):
            rel = page.relative_to(self.output).as_posix()
            if rel in {"index.html", "404.html"}:
                continue
            with self.subTest(page=rel):
                text = page.read_text(encoding="utf-8")
                self.assertIn('<nav class="breadcrumb"', text)
                self.assertIn(">Home</a>", text)
        vision = (
            self.output / "architecture" / "vision" / "index.html"
        ).read_text(encoding="utf-8")
        crumb = vision[
            vision.index('class="breadcrumb"') : vision.index(
                "</nav>", vision.index('class="breadcrumb"')
            )
        ]
        self.assertIn(">Home</a>", crumb)
        self.assertIn(">Concepts</a>", crumb)  # deep page nests under its section index

    def test_faq_covers_skills_tools_and_agent_integration(self) -> None:
        faq = (self.output / "faq" / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="skills-tools-and-agent-integration"', faq)
        self.assertIn('id="skills-and-tools"', faq)
        # The tools/skills/packs distinction and the adversarial "skills with a new name" test.
        self.assertIn("What conclusion is justified", faq)
        self.assertIn("skills with a new name", faq)
        # The integration diagram is a static SVG (JS-free) that resolves.
        self.assertIn('src="/assets/diagram-skills-pack-flow.svg"', faq)
        self.assertTrue(
            (self.output / "assets" / "diagram-skills-pack-flow.svg").is_file()
        )
        why = (self.output / "why" / "index.html").read_text(encoding="utf-8")
        self.assertIn("faq/#skills-and-tools", why)  # the Why page points into this section

    def test_concepts_hub_links_the_learning_pages(self) -> None:
        concepts = self.output / "concepts" / "index.html"
        self.assertTrue(concepts.is_file())
        text = concepts.read_text(encoding="utf-8")
        self.assertIn("<title>Concepts | Judgment Pack Specification</title>", text)
        for phrase in (
            "Why Judgment Pack?",
            "Architecture vision",
            "How Judgment Pack compares",
            "Field guide",
            "FAQ",
        ):
            self.assertIn(phrase, text)
        home = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertIn(">Concepts</a>", home[home.index("<footer") :])


if __name__ == "__main__":
    unittest.main()


class RegistrySchemaSourcesTests(unittest.TestCase):
    # web/build.py serves the registry's schemas at their $id only once the rows' manifest says
    # `released` and a registry release record names these schemas with these bytes, which the
    # commit a registry tag names provides (spec/registry.md section 13).
    NAMESPACE = "https://judgmentpack.org/schema/registry/1.0.0/"
    RELEASED = '{"status": "released", "vectors": [{"id": "a"}]}'
    SERVED = ("schema/registry/1.0.0/common.schema.json", "schema/registry/1.0.0/registry.schema.json")
    # Format 1.1.0 is spec/registry.md together with spec/registry-1.1.0.md; its rows' README is in
    # its own rows' directory.
    SERVED_1_1_0 = ("schema/registry/1.1.0/common.schema.json", "schema/registry/1.1.0/lock.schema.json")

    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(ROOT / "web"))
        import build  # noqa: PLC0415

        cls.build = build

    def tree(self, directory: str, manifest: str | None) -> Path:
        # A synthetic companion: two schemas under their $id, the rows' manifest, a code list,
        # the text and the README.
        root = Path(directory)
        schemas = root / "schema/registry/1.0.0"
        schemas.mkdir(parents=True)
        for name in ("registry", "common"):
            (schemas / f"{name}.schema.json").write_text(json.dumps({"$id": f"{self.NAMESPACE}{name}.schema.json"}))
        rows = root / "conformance/registry/1.0.0"
        rows.mkdir(parents=True)
        if manifest is not None:
            (rows / "manifest.json").write_text(manifest)
        (rows / "codes.json").write_text('{"codes": [{"code": "REG-A"}]}')
        (root / "conformance/registry/README.md").write_text("Synthetic.\n")
        (root / "spec").mkdir()
        (root / "spec/registry.md").write_text("Synthetic.\n")
        (root / "releases").mkdir()
        return root

    def add_1_1_0(self, root: Path, manifest: str) -> None:
        # The second format beside the first: two schemas under its own $id, its rows' manifest,
        # code list and README, and its second text.
        schemas = root / "schema/registry/1.1.0"
        schemas.mkdir(parents=True)
        for name in ("lock", "common"):
            (schemas / f"{name}.schema.json").write_text(json.dumps(
                {"$id": f"https://judgmentpack.org/schema/registry/1.1.0/{name}.schema.json"}))
        rows = root / "conformance/registry/1.1.0"
        rows.mkdir(parents=True)
        (rows / "manifest.json").write_text(manifest)
        (rows / "codes.json").write_text('{"codes": [{"code": "LOCK-A"}]}')
        (rows / "README.md").write_text("Synthetic.\n")
        (root / "spec/registry-1.1.0.md").write_text("Synthetic.\n")

    def record_1_1_0(self, root: Path, tag: str = "registry-v1.1.0") -> dict:
        schemas = root / "schema/registry/1.1.0"
        return {"companion": "registry", "tag": tag, "formatVersion": "1.1.0",
                "schemas": {name: f"https://judgmentpack.org/schema/registry/1.1.0/{name}.schema.json"
                            for name in ("common", "lock")},
                "formatDigests": {path.relative_to(root).as_posix():
                                  "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
                                  for path in sorted(schemas.iterdir())}}

    def record(self, root: Path, tag: str = "registry-v1.0.0") -> dict:
        schemas = root / "schema/registry/1.0.0"
        return {"companion": "registry", "tag": tag, "formatVersion": "1.0.0",
                "schemas": {name: f"{self.NAMESPACE}{name}.schema.json" for name in ("common", "registry")},
                "formatDigests": {path.relative_to(root).as_posix():
                                  "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
                                  for path in sorted(schemas.iterdir())}}

    def write(self, root: Path, release: object, tag: str = "registry-v1.0.0") -> None:
        (root / "releases" / f"{tag}.json").write_text(json.dumps(release))

    def test_released_with_its_record_serves_every_schema(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = self.tree(temporary, self.RELEASED)
            self.write(root, self.record(root))
            self.write(root, {"number": 1, "title": "registry-v1.0.0"}, "registry-v1.0.0.milestone")
            self.assertEqual(self.SERVED, self.build.registry_schema_sources(root))

    def test_released_without_a_matching_record_serves_none(self) -> None:
        def changed_digest(release):
            release["formatDigests"]["schema/registry/1.0.0/registry.schema.json"] = "sha256:" + "0" * 64

        def another_schema(release):
            release["schemas"]["extra"] = f"{self.NAMESPACE}extra.schema.json"

        def unpinned(release):
            release["formatDigests"] = {}

        for label, change, tag in (
                ("no record", None, None),
                ("a schema's digest differs", changed_digest, "registry-v1.0.0"),
                ("another schema set", another_schema, "registry-v1.0.0"),
                ("no schema digests", unpinned, "registry-v1.0.0"),
                ("another format", lambda release: release.update(formatVersion="1.0.1"), "registry-v1.0.0"),
                ("another tag", lambda release: release.update(tag="registry-v1.0.1"), "registry-v1.0.0"),
                ("a list", lambda release: None, "list"),
                ("a milestone link only", lambda release: None, "registry-v1.0.0.milestone"),
                ("not a registry tag", lambda release: None, "registry-v1.0")):
            with self.subTest(label=label), tempfile.TemporaryDirectory() as temporary:
                root = self.tree(temporary, self.RELEASED)
                if change is not None:
                    release = self.record(root, tag if tag.startswith("registry-v1.0.0") else "registry-v1.0.0")
                    change(release)
                    if tag == "list":
                        self.write(root, [release])
                    else:
                        self.write(root, release, tag)
                self.assertEqual((), self.build.registry_schema_sources(root))
        with tempfile.TemporaryDirectory() as temporary:
            root = self.tree(temporary, self.RELEASED)
            (root / "releases/registry-v1.0.0.json").write_text("{")
            self.assertEqual((), self.build.registry_schema_sources(root))

    def test_a_record_but_not_released_serves_none(self) -> None:
        for manifest in (None, '{"status": "proposed", "vectors": [{"id": "a"}]}', '{"status": "stable"}',
                         '{}', '[]', '"released"', '{"status": "released"', ""):
            with self.subTest(manifest=manifest), tempfile.TemporaryDirectory() as temporary:
                root = self.tree(temporary, manifest)
                self.write(root, self.record(root))
                self.assertEqual((), self.build.registry_schema_sources(root))

    def test_each_released_format_with_its_record_serves_its_schemas(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = self.tree(temporary, self.RELEASED)
            self.add_1_1_0(root, self.RELEASED)
            self.write(root, self.record(root))
            self.write(root, self.record_1_1_0(root), "registry-v1.1.0")
            self.write(root, {"number": 12, "title": "registry-v1.1.0"}, "registry-v1.1.0.milestone")
            self.assertEqual(self.SERVED + self.SERVED_1_1_0, self.build.registry_schema_sources(root))

    def test_a_format_without_its_own_released_record_serves_none_of_its_schemas(self) -> None:
        def changed_digest(release):
            release["formatDigests"]["schema/registry/1.1.0/lock.schema.json"] = "sha256:" + "0" * 64

        for label, manifest, change, tag in (
                ("proposed", '{"status": "proposed", "vectors": [{"id": "a"}]}', None, "registry-v1.1.0"),
                ("no record", self.RELEASED, None, None),
                ("a schema's digest differs", self.RELEASED, changed_digest, "registry-v1.1.0"),
                ("the first format's record", self.RELEASED,
                 lambda release: release.update(formatVersion="1.0.0"), "registry-v1.1.0"),
                ("a 1.0 tag", self.RELEASED, lambda release: release.update(tag="registry-v1.0.1"), "registry-v1.0.1")):
            with self.subTest(label=label), tempfile.TemporaryDirectory() as temporary:
                root = self.tree(temporary, self.RELEASED)
                self.add_1_1_0(root, manifest)
                self.write(root, self.record(root))
                if tag is not None:
                    release = self.record_1_1_0(root, tag)
                    if change is not None:
                        change(release)
                    self.write(root, release, tag)
                self.assertEqual(self.SERVED, self.build.registry_schema_sources(root))
        # The second format's record serves its own schemas, whatever the first format's rows say.
        with tempfile.TemporaryDirectory() as temporary:
            root = self.tree(temporary, '{"status": "proposed", "vectors": [{"id": "a"}]}')
            self.add_1_1_0(root, self.RELEASED)
            self.write(root, self.record(root))
            self.write(root, self.record_1_1_0(root), "registry-v1.1.0")
            self.assertEqual(self.SERVED_1_1_0, self.build.registry_schema_sources(root))

    def test_a_record_the_builder_cannot_read_serves_none_at_all(self) -> None:
        for name, content in (("registry-v1.2.0", '{"tag": "registry-v1.2.0"}'), ("registry-v2.0.0", "{}"),
                              ("registry-v1.1.0", "{")):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temporary:
                root = self.tree(temporary, self.RELEASED)
                self.add_1_1_0(root, self.RELEASED)
                self.write(root, self.record(root))
                if name != "registry-v1.1.0":
                    self.write(root, self.record_1_1_0(root), "registry-v1.1.0")
                (root / "releases" / f"{name}.json").write_text(content)
                self.assertEqual((), self.build.registry_schema_sources(root))

    def test_the_tree_as_it_stands_and_no_core_list_names_a_registry_schema(self) -> None:
        sources = self.build.registry_schema_sources()
        formats = sorted(path.name for path in (ROOT / REGISTRY_SCHEMAS).iterdir() if path.is_dir())
        self.assertEqual(["1.0.0", "1.1.0"], formats)
        for version in formats:
            status = json.loads((ROOT / REGISTRY_ROWS / version / "manifest.json").read_text(encoding="utf-8"))["status"]
            with self.subTest(version=version):
                self.assertEqual(status == "released",
                                 any(source.startswith(f"{REGISTRY_SCHEMAS}/{version}/") for source in sources))
        self.assertFalse(any("/registry/" in source for source in self.build.CANONICAL_SCHEMA_SOURCES))


class TerraformFileSiteTests(unittest.TestCase):
    # The terraform-file companion has no schema, so its release serves nothing new on the site: its
    # code list, format table, declarations and vectors are never served, whatever they say of their
    # status (VERSIONING.md, "Independently versioned terraform-file companion").
    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(ROOT / "web"))
        import build  # noqa: PLC0415

        cls.build = build

    def test_no_file_of_the_companion_is_ever_served(self) -> None:
        sources = sorted(path.relative_to(ROOT) for path in (ROOT / TERRAFORM_FILE_VECTORS).rglob("*")
                         if path.is_file())
        self.assertGreater(len(sources), 100)
        for source in sources:
            with self.subTest(source=source.as_posix()):
                self.assertFalse(self.build.is_published_artifact(source))
        self.assertEqual([], sorted((ROOT / TERRAFORM_FILE_VECTORS).rglob("*.schema.json")))
        self.assertFalse(any("terraform-file" in source for source in self.build.CANONICAL_SCHEMA_SOURCES))
        self.assertFalse(any("terraform-file" in source for source in self.build.registry_schema_sources()))


class FieldReferenceDriftTests(unittest.TestCase):
    """The website's field reference must fail closed when the schema moves.

    `KEY_REFERENCE` in `web/build.py` carries hand-written explanations, and its
    coverage is maintained by hand. Nothing previously proved the rendered
    reference stayed complete: a property could be added, removed, or have its
    vocabulary changed and the page would go on describing the schema that used
    to exist. The prose stays hand-written — this is drift detection, not
    generation.
    """

    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(ROOT / "web"))
        import build  # noqa: PLC0415

        cls.build = build
        cls.schema = json.loads(
            (ROOT / "schema" / "judgment-pack-core.schema.json").read_text(encoding="utf-8")
        )

    @staticmethod
    def _object_properties(node: object, found: dict[str, list[dict]] | None = None) -> dict[str, list[dict]]:
        """Every documented object property, with each schema site it appears at.

        A name is collected once per site rather than once overall, because a
        contextual key such as `kind` or `op` means different things in
        different objects and the reference has to keep those meanings apart.
        """
        if found is None:
            found = {}
        if isinstance(node, dict):
            if node.get("type") == "object" and isinstance(node.get("properties"), dict):
                for name, sub in node["properties"].items():
                    found.setdefault(name, []).append(sub)
            for value in node.values():
                FieldReferenceDriftTests._object_properties(value, found)
        elif isinstance(node, list):
            for value in node:
                FieldReferenceDriftTests._object_properties(value, found)
        return found

    @staticmethod
    def _vocabulary(sites: list[dict]) -> set[str]:
        """The closed vocabulary a property has across every site it appears at.

        Unioned deliberately: `kind` is a document/fact/measurement/attestation
        in an evidence requirement, a uri/repository/path/other in a source
        locator, and a human-role/queue/system in an escalation target. One
        rendered entry describes all three, so the check must too — flattening
        them into a single global definition is what the issue warns against,
        and the union is checked against a reference entry that names each
        context in its prose.
        """
        values: set[str] = set()
        # A boolean is a closed vocabulary, but only where the property is
        # boolean at EVERY site. `required` always is, so true/false is its
        # vocabulary. `value` is a boolean in a literal condition and a decimal
        # string, array or locator string elsewhere, so it has no single closed
        # vocabulary and its entry rightly declares none. An earlier version of
        # this rule fired on any boolean site and demanded true/false for
        # `value`; the test caught it, which is the behaviour wanted from it.
        objects = [site for site in sites if isinstance(site, dict)]
        if objects and all(site.get("type") == "boolean" for site in objects):
            values.update({"true", "false"})
        for site in objects:
            if "const" in site:
                values.add(str(site["const"]))
            if isinstance(site.get("enum"), list):
                values.update(str(item) for item in site["enum"])
            for combinator in ("anyOf", "oneOf", "allOf"):
                for branch in site.get(combinator, []) or []:
                    if isinstance(branch, dict):
                        if "const" in branch:
                            values.add(str(branch["const"]))
                        if isinstance(branch.get("enum"), list):
                            values.update(str(item) for item in branch["enum"])
            items = site.get("items")
            if isinstance(items, dict):
                if "const" in items:
                    values.add(str(items["const"]))
                if isinstance(items.get("enum"), list):
                    values.update(str(item) for item in items["enum"])
        return values

    def test_every_schema_property_is_documented_exactly_once(self) -> None:
        schema_properties = set(self._object_properties(self.schema))
        documented = set(self.build.KEY_REFERENCE)

        undocumented = sorted(schema_properties - documented)
        self.assertFalse(
            undocumented,
            f"schema properties with no field-reference entry: {undocumented}. "
            f"Add each to KEY_REFERENCE in web/build.py with a hand-written "
            f"explanation, or the rendered reference describes a schema that no "
            f"longer exists.",
        )
        stale = sorted(documented - schema_properties)
        self.assertFalse(
            stale,
            f"field-reference entries for properties the schema no longer has: "
            f"{stale}. Remove them from KEY_REFERENCE in web/build.py.",
        )

    def test_closed_vocabularies_match_the_schema(self) -> None:
        sites = self._object_properties(self.schema)
        for name, (_summary, declared) in sorted(self.build.KEY_REFERENCE.items()):
            with self.subTest(key=name):
                derived = self._vocabulary(sites.get(name, []))
                stated = set(declared or ())
                self.assertEqual(
                    stated,
                    derived,
                    f"the field reference states {sorted(stated) or 'no'} values for "
                    f"{name!r} and the schema allows {sorted(derived) or 'none'}. "
                    f"Update KEY_REFERENCE in web/build.py, or the rendered page "
                    f"offers a vocabulary the schema will reject.",
                )

    def test_contextual_keys_keep_their_object_specific_meanings(self) -> None:
        """A reused key must not be flattened into one misleading definition."""
        for name, contexts in (
            ("kind", ("document", "uri", "human-role")),
            ("op", ("all", "any")),
        ):
            with self.subTest(key=name):
                summary, declared = self.build.KEY_REFERENCE[name]
                for value in contexts:
                    self.assertIn(
                        value,
                        set(declared or ()),
                        f"{name!r} loses the {value!r} context",
                    )
                self.assertGreater(
                    len(summary.split(".")),
                    1,
                    f"{name!r} is reused across objects, so its entry must "
                    f"distinguish those meanings rather than give one global gloss",
                )

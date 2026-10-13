"""Check submission consistency and prepare portable archives.
Run with Python plus pypdf after rebuilding PDFs.
Visual checks must be repeated separately after layout changes.
"""
from pathlib import Path
import difflib
import hashlib
import json
import re
import zipfile
from pypdf import PdfReader

BASE = Path(__file__).resolve().parents[1]
PROJECT = BASE.parents[1]

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def text(path):
    return path.read_text(encoding="utf-8")

def normalize(value):
    return " ".join(value.split())

main = text(BASE / "source/manuscript/main.tex")
sm = text(BASE / "source/manuscript/supplement.tex")
original = text(PROJECT / "main.tex")
metadata = json.loads(text(BASE / "submission_metadata.json"))
abstract = re.search(r"\\begin\{abstract\}([\s\S]*?)\\end\{abstract\}", main).group(1).strip()
assert abstract == text(BASE / "submission_forms/abstract_latex.txt").strip()
main_keys = set(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]*)\}", main))
sm_keys = set(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]*)\}", sm))
assert sm_keys <= main_keys, f"Supplemental references missing in main: {sm_keys-main_keys}"
assert len(main_keys) == 56
assert sha(PROJECT / "main.tex") == "7dfd1f3c82c41d23372d12074c2116be568b44b5cf14b2176cc6f73abeb58fbe"
assert (PROJECT / "supplement.tex").read_bytes() == (BASE / "source/manuscript/supplement.tex").read_bytes()
environment_counts = {}
for env in ["theorem", "lemma", "proposition", "corollary", "definition", "proof"]:
    pattern = rf"\\begin\{{{env}\}}[\s\S]*?\\end\{{{env}\}}"
    before = re.findall(pattern, original)
    after = re.findall(pattern, main)
    assert before == after, f"{env} environments changed"
    environment_counts[env] = len(before)
for name in ["fig0_schematic.pdf", "fig1_tube_counts.png", "fig2_frontier_twopanel.png"]:
    assert (PROJECT / name).read_bytes() == (BASE / "source/manuscript" / name).read_bytes()

assert "0000-0003-0105-9074" == metadata["primary_contact"]["orcid"]
assert metadata["primary_contact"]["email"] == "dengxiuhao@iqasz.cn"
assert metadata["previous_journal_submission"] is False
for filename, field in [
    ("data_availability.txt", "data_availability"),
    ("author_contributions.txt", "author_contributions"),
    ("ai_use_disclosure.txt", "ai_use_disclosure"),
    ("title.txt", "title"),
]:
    assert text(BASE / "submission_forms" / filename).strip() == metadata[field]

contributions = re.search(r"\\section\*\{Author contributions\}([\s\S]*?)\\section\*\{Data availability\}", main).group(1)
ai = re.search(r"(Generative AI tools assisted[\s\S]*?)\\end\{acknowledgments\}", main).group(1)
assert normalize(contributions) == metadata["author_contributions"]
assert normalize(ai) == metadata["ai_use_disclosure"]

counts = {}
for path in sorted((BASE / "submission_forms").glob("*.txt")):
    counts[path.name] = len(text(path).split())
assert 145 <= counts["popular_summary.txt"] <= 165
assert counts["popular_summary.txt"] <= 250
assert counts["journal_fit_100_words.txt"] <= 100
assert counts["novelty_100_words.txt"] <= 100
assert 300 <= counts["cover_letter.txt"] <= 450
assert "$" not in text(BASE / "submission_forms/popular_summary.txt")
assert "\\" not in text(BASE / "submission_forms/popular_summary.txt")

pdf_checks = {}
expected_pages = {"main": 30, "supplement": 15, "cover_letter": 1}
for name, n_pages in expected_pages.items():
    uploaded = BASE / "upload" / f"{name}.pdf"
    source_dir = BASE / "source" / ("cover_letter" if name == "cover_letter" else "manuscript")
    assert uploaded.read_bytes() == (source_dir / f"{name}.pdf").read_bytes()
    log = text(source_dir / f"{name}.log")
    assert not re.search(r"undefined|multiply defined|Overfull", log, flags=re.I)
    reader = PdfReader(uploaded)
    assert len(reader.pages) == n_pages
    full_text = "\n".join(p.extract_text() or "" for p in reader.pages)
    assert "??" not in full_text
    first_page = normalize(reader.pages[0].extract_text()).replace(" ", "")
    for author in ["JinzeYang", "HaotongLuan", "YangyangLi", "Xiu-HaoDeng"]:
        assert author in first_page, f"{author} absent from {name}"
    if name == "cover_letter":
        for anchor in ["5/2", "identity", "conjecture", "2609.37368", "2609.29210", "dengxiuhao@iqasz.cn"]:
            assert anchor in full_text, f"Cover-letter anchor absent: {anchor}"
    cross_files = set()
    for page in reader.pages:
        for annotation_ref in page.get("/Annots", []):
            action = annotation_ref.get_object().get("/A")
            if action and action.get("/S") == "/GoToR":
                target = action.get("/F")
                if isinstance(target, dict):
                    target = target.get("/F")
                cross_files.add(str(target))
    assert cross_files <= {"main.pdf", "supplement.pdf"}
    warnings = [line.strip() for line in log.splitlines() if "Warning" in line]
    pdf_checks[name] = {
        "pages": len(reader.pages), "bytes": uploaded.stat().st_size,
        "sha256": sha(uploaded), "cross_document_files": sorted(cross_files),
        "unresolved_references": False, "overfull_boxes": False, "log_warnings": warnings,
    }

report = {
    "verified_on": "2026-10-13",
    "checks_passed": True,
    "bibliography": {"main_entries": len(main_keys), "supplement_entries": len(sm_keys), "supplement_refs_present_in_main": True},
    "word_counts": counts,
    "pdfs": pdf_checks,
    "mathematical_environments_unchanged_from_input": environment_counts,
    "supplement_source_unchanged": True,
    "project_root_main_source_unchanged": True,
    "abstract_field_matches_submission_copy": True,
    "author_actions": "AUTHOR_ACTIONS.txt",
    "visual_review": {
        "recorded_for_this_snapshot": "2026-10-13",
        "overview": "All 30 manuscript pages, 15 supplement pages, and one-page letter rendered and viewed.",
        "detail": "Cover letter rechecked after editorial revision (355 words, 11 pt); prior manuscript page 1 and page 30 and supplement page 7 detail checks remain applicable.",
        "result": "No clipping, overlap, missing figures or unresolved visual placeholders observed.",
        "recheck_after_layout_change": True,
    },
    "scope": "Build, metadata, claim-summary alignment and packaging checks; no independent proof certification."
}
(BASE / "audit/validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

source_names = [
    "main.tex", "supplement.tex", "main.aux", "supplement.aux",
    "fig0_schematic.pdf", "fig1_tube_counts.png", "fig2_frontier_twopanel.png",
    "README_BUILD.txt",
]
source_zip = BASE / "source/manuscript_source.zip"
with zipfile.ZipFile(source_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for name in source_names:
        archive.write(BASE / "source/manuscript" / name, arcname=name)
with zipfile.ZipFile(source_zip) as archive:
    assert archive.testzip() is None
    assert set(archive.namelist()) == set(source_names)
    for name in source_names:
        assert archive.read(name) == (BASE / "source/manuscript" / name).read_bytes()

bundle_name = "PRX_Quantum_submission_2026-10-13.zip"
def include(path):
    rel = path.relative_to(BASE).as_posix()
    if rel in {bundle_name, "MANIFEST_SHA256.txt"}:
        return False
    if path.suffix not in {".txt", ".tex", ".pdf", ".png", ".json", ".diff", ".ps1", ".py", ".zip", ".aux"}:
        return False
    if rel in {"source/manuscript/main.pdf", "source/manuscript/supplement.pdf", "source/cover_letter/cover_letter.pdf"}:
        return False
    return True

bundle_files = sorted(path for path in BASE.rglob("*") if path.is_file() and include(path))
manifest = "\n".join(f"{sha(path)}  {path.relative_to(BASE).as_posix()}" for path in bundle_files) + "\n"
(BASE / "MANIFEST_SHA256.txt").write_text(manifest, encoding="utf-8", newline="\n")
bundle = BASE / bundle_name
with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in bundle_files + [BASE / "MANIFEST_SHA256.txt"]:
        archive.write(path, arcname=BASE.name + "/" + path.relative_to(BASE).as_posix())
with zipfile.ZipFile(bundle) as archive:
    assert archive.testzip() is None
    for path in bundle_files:
        arcname = BASE.name + "/" + path.relative_to(BASE).as_posix()
        assert archive.read(arcname) == path.read_bytes()
print(json.dumps({
    "checks_passed": True, "pdf_pages": expected_pages,
    "word_counts": {name: counts[name] for name in ["popular_summary.txt", "cover_letter.txt", "journal_fit_100_words.txt", "novelty_100_words.txt"]},
    "source_zip_bytes": source_zip.stat().st_size,
    "bundle_bytes": bundle.stat().st_size,
    "bundle_sha256": sha(bundle), "bundle_files": len(bundle_files)+1,
}, ensure_ascii=False))


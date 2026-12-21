#!/usr/bin/env python3
"""Validate Editorial Zine Composer repository state without external dependencies.

Checks structural invariants that must hold for any version, rather than pinning
strings from a particular release run. Reports every problem found in one pass.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]

MANIFEST = ROOT / "eval" / "manifest.yaml"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
CHECKSUMS = ROOT / "artifacts" / "renderer-run-20260808-openai-imagegen-wm1" / "checksums.sha256"

MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HTML_SRC = re.compile(r"<img[^>]*\ssrc=[\"']([^\"']+)[\"']", re.IGNORECASE)
SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Paths named in prose inside backticks. These are not links, so nothing
# resolves them, which is exactly how a document ends up pointing at a file that
# was never published. Only directory-qualified paths are checked, so a bare
# filename mentioned in passing does not trip it.
BACKTICK_PATH = re.compile(r"`([A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)+\.[A-Za-z0-9]{1,6})`")

# User-facing documents a visitor is expected to reach. Keep this list short:
# it is the contract for what the repository promises to explain.
USER_FACING_DOCS = [
    ROOT / "README.md",
    ROOT / "README.zh-TW.md",
    ROOT / "SKILL.md",
    ROOT / "CHANGELOG.md",
    ROOT / "docs" / "INSTALLATION.md",
    ROOT / "docs" / "QUICKSTART.md",
    ROOT / "docs" / "ANCHORED-ABSTRACTION.md",
    ROOT / "docs" / "EXAMPLES.md",
    ROOT / "docs" / "PRODUCTION-HANDOFF.md",
    ROOT / "docs" / "PIXEL-TRUE.md",
    ROOT / "docs" / "EARLIER-EXAMPLES.md",
]

SOCIAL_PREVIEW = ROOT / "docs" / "images" / "social-preview.png"


class Report:
    """Collects every failure so one run surfaces the full picture."""

    def __init__(self) -> None:
        self.errors: list[str] = []

    def fail(self, message: str) -> None:
        self.errors.append(message)

    def check(self, condition: bool, message: str) -> bool:
        if not condition:
            self.fail(message)
        return condition

    def read(self, path: Path) -> str | None:
        if not path.is_file():
            self.fail(f"missing required file: {path.relative_to(ROOT)}")
            return None
        return path.read_text(encoding="utf-8")


def scalar(text: str, key: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*([^#\n]+?)\s*$", text)
    return match.group(1).strip().strip("\"'") if match else None


def split_frontmatter(text: str) -> tuple[str, str] | None:
    """Return (frontmatter, body) for a leading --- delimited block."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    return text[4:end], text[end + 4 :]


def parse_frontmatter_keys(front: str) -> list[str]:
    """Top-level keys only; indented continuation lines belong to the key above."""
    keys = []
    for line in front.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[:1].isspace():  # continuation of a multi-line value
            continue
        if ":" in line:
            keys.append(line.split(":", 1)[0].strip())
    return keys


def validate_skill(report: Report) -> None:
    text = report.read(ROOT / "SKILL.md")
    if text is None:
        return

    parts = split_frontmatter(text)
    if not report.check(parts is not None, "SKILL.md must open with a closed YAML frontmatter block"):
        return
    front, body = parts

    keys = parse_frontmatter_keys(front)
    report.check(
        keys[:2] == ["name", "description"],
        f"SKILL.md frontmatter must start with name then description, found: {keys}",
    )

    name = scalar(front, "name")
    if report.check(name is not None, "SKILL.md frontmatter is missing name"):
        report.check(
            bool(SKILL_NAME.fullmatch(name)) and len(name) <= 64,
            f"SKILL.md name must be lowercase-hyphenated and <=64 chars: {name!r}",
        )

    # description may span multiple lines; measure the whole value.
    match = re.search(r"(?ms)^description:[ \t]*(.*?)(?=^\S|\Z)", front)
    if report.check(match is not None, "SKILL.md frontmatter is missing description"):
        description = " ".join(match.group(1).split())
        report.check(bool(description), "SKILL.md description is empty")
        report.check(
            len(description) <= 1024,
            f"SKILL.md description is {len(description)} chars, limit is 1024",
        )

    report.check(bool(body.strip()), "SKILL.md has no body after the frontmatter")
    report.check(
        body.lstrip().startswith("# "),
        "SKILL.md body must open with a level-1 heading",
    )


def validate_version_consistency(report: Report) -> None:
    """VERSION is the single source of truth; user-facing READMEs must state it."""
    raw = report.read(ROOT / "VERSION")
    if raw is None:
        return
    version = raw.strip()
    if not report.check(
        bool(re.fullmatch(r"\d+\.\d+\.\d+(-[0-9A-Za-z.]+)?$", version)),
        f"VERSION is not semver: {version!r}",
    ):
        return

    for readme in (ROOT / "README.md", ROOT / "README.zh-TW.md"):
        text = report.read(readme)
        if text is not None:
            report.check(
                version in text,
                f"{readme.name} does not state the current version {version}",
            )

    manifest = report.read(MANIFEST)
    if manifest is not None:
        report.check(
            scalar(manifest, "package_version") == version,
            f"eval/manifest.yaml package_version does not match VERSION ({version})",
        )


def validate_plugin(report: Report) -> None:
    """The Claude Code plugin must install the root SKILL.md under its own name and version."""
    try:
        plugin = json.loads(report.read(PLUGIN) or "null")
        market = json.loads(report.read(MARKETPLACE) or "null")
    except ValueError as exc:
        report.fail(f"plugin manifest is not valid JSON: {exc}")
        return
    if plugin is None or market is None:
        return
    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    parts = split_frontmatter(skill_text)
    skill_name = scalar(parts[0], "name") if parts else None
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    report.check(plugin.get("name") == skill_name,
                 f"plugin.json name {plugin.get('name')!r} differs from SKILL.md name {skill_name!r}")
    report.check(plugin.get("version") == version,
                 f"plugin.json version {plugin.get('version')!r} differs from VERSION {version!r}")
    report.check(plugin.get("skills") == "./",
                 "plugin.json must point skills at the repository root so the root SKILL.md is the one installed")
    entries = [p for p in market.get("plugins", []) if p.get("name") == plugin.get("name")]
    report.check(len(entries) == 1 and entries[0].get("source") == "./",
                 "marketplace.json must list the plugin once with source ./")


def validate_social_preview(report: Report) -> None:
    """GitHub's social preview: PNG, 1280x640, under 1 MB. Read from the IHDR chunk."""
    if not report.check(SOCIAL_PREVIEW.is_file(), "missing docs/images/social-preview.png"):
        return
    with open(SOCIAL_PREVIEW, "rb") as handle:
        header = handle.read(24)
    if not report.check(header[:8] == b"\x89PNG\r\n\x1a\n", "social-preview.png is not a PNG"):
        return
    size = (int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big"))
    report.check(size == (1280, 640), f"social-preview.png is {size[0]}x{size[1]}, expected 1280x640")
    report.check(SOCIAL_PREVIEW.stat().st_size < 1_000_000, "social-preview.png is 1 MB or larger")


def validate_user_facing_docs(report: Report) -> None:
    for path in USER_FACING_DOCS:
        report.read(path)


def validate_evidence(report: Report) -> None:
    """Verify renderer artifacts when present.

    The checksum manifest is always validated for format and internal consistency.
    Byte-level verification only runs when the artifacts themselves are checked in,
    so a slimmed publication copy stays valid while the evidence repository is
    still fully verifiable.
    """
    text = report.read(CHECKSUMS)
    if text is None:
        return

    rows = [row for row in text.splitlines() if row.strip()]
    report.check(bool(rows), "checksum manifest is empty")

    seen: set[str] = set()
    present = 0
    for row in rows:
        match = re.fullmatch(r"([0-9a-f]{64})  (\S.+)", row)
        if not report.check(match is not None, f"malformed checksum row: {row!r}"):
            continue
        expected, relative = match.groups()
        if not report.check(relative not in seen, f"duplicate checksum path: {relative}"):
            continue
        seen.add(relative)

        artifact = CHECKSUMS.parent / relative
        if not artifact.is_file():
            continue  # artifacts may live outside this copy of the repository
        present += 1
        actual = hashlib.sha256(artifact.read_bytes()).hexdigest()
        report.check(actual == expected, f"checksum mismatch: {relative}")

    manifest = report.read(MANIFEST)
    if manifest is not None:
        declared = scalar(manifest, "checksum_entries")
        if declared is not None:
            report.check(
                declared == str(len(rows)),
                f"eval/manifest.yaml declares {declared} checksum entries, manifest has {len(rows)}",
            )

    if not present and rows:
        print(f"note: none of the {len(rows)} checksummed artifacts are in this copy; byte verification skipped")
    if present and present != len(rows):
        report.fail(f"partial artifact set: {present} of {len(rows)} checksummed files present")


def iter_link_targets(text: str) -> list[str]:
    return MARKDOWN_LINK.findall(text) + HTML_SRC.findall(text)


def validate_internal_links(report: Report) -> None:
    root = ROOT.resolve()
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for raw in iter_link_targets(text):
            target = raw.strip()
            if target.startswith("<") and ">" in target:
                target = target[1 : target.index(">")]
            else:
                target = re.split(r"\s+[\"']", target, maxsplit=1)[0]
            if not target or target.startswith("#") or urlparse(target).scheme:
                continue
            target = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                report.fail(f"{path.relative_to(ROOT)} -> link escapes repository: {target}")
                continue
            if not resolved.exists():
                report.fail(f"{path.relative_to(ROOT)} -> missing: {target}")

        # Archived documents record paths as they were when written. Correcting
        # them would falsify the record, so they are exempt.
        if "archive" in path.relative_to(ROOT).parts:
            continue
        for quoted in BACKTICK_PATH.findall(text):
            relative = (path.parent / quoted).resolve()
            absolute = (root / quoted).resolve()
            if not relative.exists() and not absolute.exists():
                report.fail(f"{path.relative_to(ROOT)} names a path that is not here: {quoted}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--skip-evidence",
        action="store_true",
        help="skip renderer artifact and checksum verification",
    )
    args = parser.parse_args()

    report = Report()
    validate_skill(report)
    validate_version_consistency(report)
    validate_user_facing_docs(report)
    validate_plugin(report)
    validate_social_preview(report)
    if not args.skip_evidence:
        validate_evidence(report)
    validate_internal_links(report)

    if report.errors:
        print(f"validation failed ({len(report.errors)} problem(s)):", file=sys.stderr)
        for error in report.errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Build/check the self-contained skill from the seven maintained source skills.

Run normally to build, or pass --check to detect source/output drift.
Only generated modules, manifest, and bundled license are managed here.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills/aman-sagar-product-engineer"
MODULES = (
    "aman-sagar-design-rules", "evidence-first-debugging",
    "product-engineering-orchestrator", "product-requirements",
    "backend-data-integrity", "application-security-review", "release-readiness",
)


def outputs():
    result = {}
    records = []
    for name in MODULES:
        source = ROOT / "skills" / name
        for file in sorted(source.rglob("*")):
            if not file.is_file():
                continue
            relative = file.relative_to(source)
            data = file.read_bytes()
            if file.suffix.lower() in {".md", ".json", ".yaml", ".yml"}:
                data = data.replace(b"\r\n", b"\n")
            source_data = data
            destination = relative
            if relative.as_posix() == "SKILL.md":
                destination = Path("guide.md")
                text = data.decode("utf-8").replace("\r\n", "\n")
                text = re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S).lstrip("\n")
                if name == "product-engineering-orchestrator":
                    for sibling in MODULES:
                        text = text.replace(f"`{sibling}`", f"[{sibling}](../{sibling}/guide.md)")
                    start = "Load one relevant entrypoint at a time"
                    paragraph = next((p for p in text.split("\n\n") if p.startswith(start)), None)
                    if paragraph is None:
                        raise ValueError("Orchestrator routing changed; review bundle adaptation")
                    text = text.replace(paragraph, "Load the relevant guide from this bundle using the links above. No companion installation is required. This workflow does not itself spawn agents, open new chats, publish, or deploy.")
                data = text.encode("utf-8")
            target = Path("references/modules") / name / destination
            result[target] = data
            records.append({"source": file.relative_to(ROOT).as_posix(), "target": target.as_posix(), "source_sha256_lf": hashlib.sha256(source_data).hexdigest(), "bundled_sha256_lf": hashlib.sha256(data).hexdigest()})
    result[Path("LICENSE.md")] = (ROOT / "LICENSE").read_bytes().replace(b"\r\n", b"\n")
    manifest = {"source_repository": "https://github.com/AmanSagar0607/NoSlopSkills", "modules": list(MODULES), "adaptations": ["Source SKILL.md files renamed guide.md and frontmatter removed to prevent nested skill discovery", "Orchestrator routes to sibling bundled guides rather than separately installed skills"], "files": records}
    result[Path("bundle-manifest.json")] = (json.dumps(manifest, indent=2) + "\n").encode()
    return result


def build(check=False):
    expected = outputs()
    actual = {p.relative_to(BUNDLE) for p in (BUNDLE / "references/modules").rglob("*") if p.is_file()}
    extra = actual - set(expected)
    if extra:
        raise SystemExit("Unexpected generated files; inspect before removing: " + ", ".join(map(str, extra)))
    drift = [str(path) for path, data in expected.items() if not (BUNDLE / path).is_file() or (BUNDLE / path).read_bytes().replace(b"\r\n", b"\n") != data]
    if check:
        if drift:
            raise SystemExit("Bundle drift: " + ", ".join(drift))
        print(f"Bundle check passed: {len(MODULES)} modules, {len(expected)} generated files")
        return
    for path, data in expected.items():
        target = BUNDLE / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f"Built {len(MODULES)} modules, {len(expected)} generated files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    build(parser.parse_args().check)

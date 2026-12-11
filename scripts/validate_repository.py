"""Targeted offline checks. Requires the existing PyYAML Python package.

Run: python scripts/validate_repository.py
Does not execute researched skills or claim behavioral readiness.
"""
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]


def validate(root):
    errors = []
    entrypoints = sorted((root / "skills").glob("*/SKILL.md"))
    hashes = set()
    allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
    for file in entrypoints:
        body = file.read_text(encoding="utf-8")
        match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", body, re.S)
        if not match:
            errors.append(f"Missing frontmatter: {file}")
            continue
        try:
            meta = yaml.safe_load(match[1])
        except yaml.YAMLError as error:
            errors.append(f"Invalid YAML: {file}: {error}")
            continue
        if not isinstance(meta, dict):
            errors.append(f"Metadata not a mapping: {file}")
            continue
        name = meta.get("name", "")
        desc = meta.get("description", "")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64 or name != file.parent.name:
            errors.append(f"Invalid skill name/folder: {file}")
        if not isinstance(desc, str) or not 1 <= len(desc.strip()) <= 1024:
            errors.append(f"Invalid description: {file}")
        if set(meta) - allowed or meta.get("license") != "MIT":
            errors.append(f"Unexpected metadata or original-content license: {file}")
        if "compatibility" in meta and (not isinstance(meta["compatibility"], str) or not 1 <= len(meta["compatibility"]) <= 500):
            errors.append(f"Invalid compatibility: {file}")
        if "metadata" in meta and (not isinstance(meta["metadata"], dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in meta["metadata"].items())):
            errors.append(f"Invalid metadata mapping: {file}")
        if not (file.parent / "evals/eval.md").is_file():
            errors.append(f"No evaluation criteria: {file}")
        digest = hashlib.sha256(body.encode()).hexdigest()
        if digest in hashes:
            errors.append(f"Duplicate entrypoint content: {file}")
        hashes.add(digest)
        # Every installed skill's links must work without the repository docs.
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if "://" not in target and not target.startswith("#"):
                resolved = (file.parent / target.split("#")[0]).resolve()
                if not resolved.is_relative_to(file.parent.resolve()):
                    errors.append(f"Installed entrypoint has external local dependency: {file}: {target}")

    local_links = 0
    for file in root.rglob("*.md"):
        if any(part in {".git", ".agents", "node_modules"} for part in file.relative_to(root).parts):
            continue
        text = file.read_text(encoding="utf-8")
        if re.search(r"\[TODO:[^\n]*\]", text):
            errors.append(f"Unfinished placeholder: {file}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" in target or target.startswith("#"):
                continue
            local_links += 1
            resolved = (file.parent / target.split("#")[0]).resolve()
            if not resolved.is_relative_to(root.resolve()) or not resolved.is_file():
                errors.append(f"Broken/escaping local link: {file}: {target}")

    data = json.loads((root / "research/ui-skills-top-100.json").read_text(encoding="utf-8"))
    order = json.loads((root / "research/directory-order.json").read_text(encoding="utf-8"))["entries"]
    entries = data["entries"]
    if len(entries) != 100 or len(order) != 100:
        errors.append("Catalogue and order snapshot must each contain 100 entries")
    identities = set()
    for position, (entry, original) in enumerate(zip(entries, order), 1):
        if any(entry.get(k) != original.get(k) for k in ("position", "name", "author", "index_link_id")) or entry["position"] != position:
            errors.append(f"Order/identity mismatch: position {position}")
        identity = (entry["author"], entry["name"])
        if identity in identities:
            errors.append(f"Duplicate catalogue identity: {identity}")
        identities.add(identity)
        for key in ("skill_url", "repository_url"):
            url = urlparse(entry.get(key) or "")
            if url.scheme != "https" or not url.netloc:
                errors.append(f"Missing/invalid URL at {position}: {key}")
        if not entry.get("description"):
            errors.append(f"Missing description: {position}")
        evaluation = entry.get("evaluation", {})
        if evaluation.get("decision") not in {"ADOPT", "ADAPT", "REFERENCE", "SKIP"}:
            errors.append(f"Missing classification: {position}")
        for field in ("practical_usefulness", "instruction_quality", "token_efficiency", "reusability_and_overlap", "tool_compatibility", "activation_scope", "real_world_execution_value", "supporting_resources", "maintenance_and_reliability", "licensing_and_redistribution"):
            if not evaluation.get(field):
                errors.append(f"Missing evaluation dimension at {position}: {field}")
        source = entry["inspection"]["source"]
        if source["accessed"] and (not re.fullmatch(r"[a-f0-9]{64}", source.get("sha256", "")) or not entry.get("source_url")):
            errors.append(f"Source access without evidence: {position}")
        if evaluation.get("decision") == "ADAPT":
            if not any(x.get("accessed") and x.get("detected_license") in {"MIT", "Apache-2.0"} for x in entry["inspection"].get("licenses", [])):
                errors.append(f"Adaptation lacks permissive license observation: {position}")
            for target in evaluation.get("integration_targets", []):
                if not (root / target).is_file():
                    errors.append(f"Missing integration destination: {target}")
    readme = (root / "README.md").read_text(encoding="utf-8")
    listed = set(re.findall(r"\]\(skills/([^/]+)/SKILL.md\)", readme))
    if listed != {p.parent.name for p in entrypoints}:
        errors.append("README skill table differs from actual skills")
    counts = {label: sum(e["evaluation"]["decision"] == label for e in entries) for label in ("ADOPT", "ADAPT", "REFERENCE", "SKIP")}
    if data["summary"]["decisions"] != counts:
        errors.append("Catalogue decision counts do not match entries")
    return errors, {"skills": len(entrypoints), "catalogue_entries": len(entries), "local_links": local_links, "decisions": counts}


if __name__ == "__main__":
    failures, summary = validate(ROOT)
    print(json.dumps({"result": "FAIL" if failures else "PASS", **summary, "errors": failures}, indent=2))
    sys.exit(bool(failures))

"""Read-only public source inspection for the frozen directory catalogue.

Run explicitly: python research/inspect_sources.py
Network responses are cached outside the checkout; no upstream code is executed.
The catalogue is updated in place. Human classification remains a separate step.
"""

import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import tempfile
import os
import urllib.error
import urllib.parse
import urllib.request
import argparse

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "research/ui-skills-top-100.json"
CACHE = Path(tempfile.gettempdir()) / "noslop-top100-source-cache"
CACHE.mkdir(exist_ok=True)
REFRESH = False


def fetch(url):
    key = CACHE / (hashlib.sha256(url.encode()).hexdigest() + ".json")
    if key.exists() and not REFRESH:
        try:
            return json.loads(key.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "NoSlopSkills-Research", "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req, timeout=25) as response:
            raw = response.read(3_000_001)
            if len(raw) > 3_000_000:
                raise ValueError("response exceeded 3 MB research limit")
            result = {"url": url, "resolved_url": response.url, "accessed": True, "sha256": hashlib.sha256(raw).hexdigest(), "text": raw.decode("utf-8")}
    except (urllib.error.URLError, TimeoutError, ValueError, UnicodeError) as error:
        result = {"url": url, "accessed": False, "error": str(error)}
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=CACHE, delete=False) as temporary:
        json.dump(result, temporary, ensure_ascii=False)
        temporary_path = temporary.name
    os.replace(temporary_path, key)
    return result


def public_result(result):
    return {key: value for key, value in result.items() if key != "text"}


def license_name(text):
    lower = text.lower()
    if "permission is hereby granted, free of charge" in lower and "mit" in lower:
        return "MIT"
    if "apache license" in lower and "version 2.0" in lower:
        return "Apache-2.0"
    if "creative commons" in lower:
        return "Creative Commons; inspect exact conditions"
    if "gnu general public license" in lower:
        return "GPL; inspect version and scope"
    if "redistribution and use in source and binary forms" in lower:
        return "BSD family; inspect clauses"
    return "Unclassified; manual review required"


def inspect_repository(repo):
    slug = repo.removeprefix("https://github.com/").removesuffix(".git").rstrip("/")
    result = fetch(f"https://api.github.com/repos/{slug}/git/trees/HEAD?recursive=1")
    data = json.loads(result.get("text", "{}")) if result["accessed"] else {}
    paths = [node["path"] for node in data.get("tree", []) if node.get("type") == "blob"]
    return slug, result, paths, data.get("truncated", False)


def inspect_entry(entry, repository):
    slug, tree_result, paths, truncated = repository
    inspection = entry["inspection"]
    inspection["repository_tree"] = {**public_result(tree_result), "truncated": truncated}
    matches = [path for path in paths if ("/" + path.lower()).endswith("/" + entry["name"].lower() + "/skill.md") or ("/" + path.lower()).endswith("/" + entry["name"].lower() + "/skill/skill.md")]
    # Current upstream layouts observed in the fetched trees, not guessed URLs.
    matches = [path for path in matches if not any(part in path.split("/") for part in ("tests", "fixtures", "test"))]
    observed = {("pbakaus/impeccable", name): f".agents/skills/impeccable/reference/{name}.md" for name in ("adapt", "animate", "audit")}
    if (slug, entry["name"]) in observed and observed[(slug, entry["name"])] in paths:
        matches.append(observed[(slug, entry["name"])])
    if "SKILL.md" in paths:
        root = fetch(f"https://raw.githubusercontent.com/{slug}/HEAD/SKILL.md")
        if re.search(r"(?m)^name:\s*['\"]?" + re.escape(entry["name"]) + r"['\"]?\s*$", root.get("text", "")):
            matches.append("SKILL.md")
    matches = sorted(set(matches), key=lambda value: ("dist/" in value or "cache/" in value, len(value), value))
    inspection["source_candidates"] = matches
    if not matches:
        inspection["source"] = {"accessed": False, "error": "No exact skill directory/name found in accessible repository tree; no guessed source claimed."}
        inspection["licenses"] = []
        return entry
    path = matches[0]
    url = f"https://raw.githubusercontent.com/{slug}/HEAD/{urllib.parse.quote(path)}"
    source = fetch(url)
    inspection["source"] = {**public_result(source), "path": path, "candidate_selection": "exact-name directory or explicitly observed upstream reference; alternatives retained"}
    entry["source_url"] = f"https://github.com/{slug}/blob/HEAD/{path}"
    body = source.get("text", "")
    import posixpath
    alias = posixpath.normpath(posixpath.join(posixpath.dirname(path), body.strip())) if len(body.splitlines()) <= 2 else None
    if alias in paths and alias.endswith(".md"):
        resolved = fetch(f"https://raw.githubusercontent.com/{slug}/HEAD/{urllib.parse.quote(alias)}")
        inspection["source_alias"] = inspection["source"]
        inspection["source"] = {**public_result(resolved), "path": alias, "candidate_selection": "followed repository-relative entrypoint alias"}
        path = alias
        source = resolved
        body = source.get("text", "")
        entry["source_url"] = f"https://github.com/{slug}/blob/HEAD/{path}"
    inspection["source_word_count"] = len(body.split()) if source["accessed"] else None
    inspection["source_headings"] = re.findall(r"(?m)^#{1,4}\s+(.+)$", body)[:5]
    inspection["source_declared_name"] = (re.search(r"(?m)^name:\s*(.+)$", body) or [None, None])[1]
    inspection["source_has_frontmatter"] = body.startswith("---")
    inspection["inspection_depth"] = "Fetched and parsed entrypoint, bounded headings, relative links, and ancestor license files; not runtime validation or a full upstream audit"
    inspection["declared_license"] = (re.search(r"(?m)^license:\s*(.+)$", body) or [None, None])[1]
    parent = Path(path).parent.as_posix()
    supporting = []
    for target in re.findall(r"\]\(([^)]+)\)", body):
        target = target.split("#")[0]
        if not target or ":" in target or target.startswith("/"):
            continue
        import posixpath
        resolved = posixpath.normpath(posixpath.join(parent, target))
        if resolved in paths and resolved.endswith((".md", ".yaml", ".json")) and resolved != path:
            supporting.append(resolved)
    # Only relevant supporting references; retain the discovered set separately.
    inspection["supporting_paths_discovered"] = list(dict.fromkeys(supporting))
    inspection["supporting_files"] = []
    for support_path in list(dict.fromkeys(supporting))[:2]:
        support = fetch(f"https://raw.githubusercontent.com/{slug}/HEAD/{urllib.parse.quote(support_path)}")
        inspection["supporting_files"].append({**public_result(support), "path": support_path, "headings": re.findall(r"(?m)^#{1,4}\s+(.+)$", support.get("text", ""))[:3]})
    parents = [Path(path).parent, *Path(path).parent.parents]
    licenses = []
    for folder in parents:
        prefix = "" if str(folder) == "." else folder.as_posix() + "/"
        candidates = [p for p in paths if p.rsplit("/", 1)[0] + "/" == prefix or (not prefix and "/" not in p)]
        for license_path in candidates:
            if re.fullmatch(r"licen[cs]e(?:\.[^.]+)?|copying(?:\.[^.]+)?", Path(license_path).name, re.I):
                license_result = fetch(f"https://raw.githubusercontent.com/{slug}/HEAD/{urllib.parse.quote(license_path)}")
                licenses.append({**public_result(license_result), "path": license_path, "detected_license": license_name(license_result.get("text", ""))})
    inspection["licenses"] = licenses
    return entry


def main():
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    # These repositories are known from successfully opened sibling directory pages.
    # Access to the actual file is still required before claiming source inspection.
    fallback = {52: "https://github.com/raphaelsalaja/skill", 66: "https://github.com/arla6ka/skills", 67: "https://github.com/mrstev3n/balise-skills", 73: "https://github.com/mrstev3n/balise-skills"}
    for entry in data["entries"]:
        if not entry["repository_url"]:
            entry["repository_url"] = fallback[entry["position"]]
            entry["repository_provenance"] = "Sibling directory page; verified independently through repository tree/source"
    repos = sorted({entry["repository_url"] for entry in data["entries"]})
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(inspect_repository, repos))
    repository_map = dict(zip(repos, results))
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda entry: inspect_entry(entry, repository_map[entry["repository_url"]]), data["entries"]))
    data["entries"] = results
    data["source_inspection_method"] = "Read-only public GitHub recursive trees; exact-name entrypoints, up to two linked local supporting files, and ancestor LICENSE/COPYING files. Cached outside checkout; no upstream code executed."
    CATALOGUE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"entries": len(results), "directory_pages_accessed": sum(e["inspection"]["directory_page_accessed"] for e in results), "original_sources_accessed": sum(e["inspection"]["source"]["accessed"] for e in results), "cache": str(CACHE)}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Refetch source URLs instead of using the external snapshot cache")
    REFRESH = parser.parse_args().refresh
    main()

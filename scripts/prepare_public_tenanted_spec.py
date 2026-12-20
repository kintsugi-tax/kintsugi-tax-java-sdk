#!/usr/bin/env python3
"""Resolve the current public Tenanted OpenAPI spec from docs.trykintsugi.com.

Discovery uses already-public docs artifacts:
  1. GET https://docs.trykintsugi.com/llms.txt
  2. Read every heading ``## Tenanted API Reference (YYYY-MM-DD)``
  3. Choose the latest date
  4. GET https://docs.trykintsugi.com/reference/tenanted-{version}.json

The dated JSON is the gated public Tenanted spec: partner/portfolio operations
are stripped and servers are stamped. Do not fetch api-doc Tenanted URLs,
``_source`` specs, or partner/portfolio documents.

This script then pins Speakeasy generation to that release:
  - workflow.yaml Tenanted input -> the dated public URL
  - Tenanted overlay Api-Version defaults -> the spec ``info.version``
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

DOCS_ORIGIN = "https://docs.trykintsugi.com"
LLMS_URL = f"{DOCS_ORIGIN}/llms.txt"
CUSTOMER_FEED = "https://api-doc.trykintsugi.com/openapi.json"
FORBIDDEN_TENANTED_FEED = "https://api-doc.trykintsugi.com/tenanted/openapi.json"
PUBLIC_TENANTED_OPS = 79
HTTP_METHODS = {"get", "post", "put", "patch", "delete", "head", "options", "trace"}
HEADING_RE = re.compile(r"^## Tenanted API Reference \((\d{4}-\d{2}-\d{2})\)\s*$", re.M)
VERSION_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TENANTED_URL_RE = re.compile(
    r"https://(?:api-doc\.trykintsugi\.com/tenanted/openapi\.json|"
    r"docs\.trykintsugi\.com/reference/tenanted-\d{4}-\d{2}-\d{2}\.json)"
)
API_VERSION_DEFAULT_RE = re.compile(r'(default:\s*")(\d{4}-\d{2}-\d{2})(")')
_PARTNER_TERM = re.compile(r"(?:^|-)(?:portfolios?|resellers?|partners?|white-labels?)(?:-|$)")
OVERLAY_NAMES = (
    "speakeasy-modifications-overlay-tenanted.yaml",
    "speakeasy-tenanted-overlay.yaml",
    "tenanted-overlay.yaml",
)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def fetch_text(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "kintsugi-sdk-generate"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            if getattr(response, "status", 200) != 200:
                raise SystemExit(f"{url} returned HTTP {response.status}")
            return response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"{url} returned HTTP {exc.code}") from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"failed to fetch {url}: {exc}") from exc


def discover_latest_version(llms_text: str) -> str:
    versions = sorted(set(HEADING_RE.findall(llms_text)))
    if not versions:
        raise SystemExit(f"{LLMS_URL} has no 'Tenanted API Reference (YYYY-MM-DD)' headings")
    return versions[-1]


def spec_url_for(version: str) -> str:
    if not VERSION_RE.match(version):
        raise SystemExit(f"invalid Tenanted version: {version}")
    return f"{DOCS_ORIGIN}/reference/tenanted-{version}.json"


def normalize_partner_name(name: str) -> str:
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", str(name))
    text = text.lower().replace("whitelabel", "white-label")
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def is_partner_surface(path: str, tags: list[str] | None = None) -> bool:
    tags = tags or []
    if any(_PARTNER_TERM.search(normalize_partner_name(tag)) for tag in tags):
        return True
    return any(segment and _PARTNER_TERM.search(normalize_partner_name(segment)) for segment in path.split("/"))


def load_public_spec(url: str, expected_version: str) -> dict:
    payload = json.loads(fetch_text(url))
    if not isinstance(payload, dict):
        raise SystemExit(f"{url} is not an OpenAPI object")
    info = payload.get("info") or {}
    version = str(info.get("version") or "")
    if version != expected_version:
        raise SystemExit(f"{url} info.version is {version!r}; expected {expected_version}")
    title = str(info.get("title") or "")
    if "Tenanted" not in title:
        raise SystemExit(f"{url} title is {title!r}; expected the public Tenanted API")

    ops = 0
    partner_hits = []
    for path, item in (payload.get("paths") or {}).items():
        if not isinstance(item, dict):
            continue
        path_tags = item.get("tags") if isinstance(item.get("tags"), list) else []
        for method, operation in item.items():
            if method.lower() not in HTTP_METHODS or not isinstance(operation, dict):
                continue
            ops += 1
            tags = operation.get("tags") if isinstance(operation.get("tags"), list) else path_tags
            if is_partner_surface(path, [str(tag) for tag in tags]):
                partner_hits.append(f"{method.upper()} {path}")
    if partner_hits:
        raise SystemExit("public Tenanted spec still contains partner operations:\n  " + "\n  ".join(partner_hits))
    if ops != PUBLIC_TENANTED_OPS:
        raise SystemExit(f"{url} has {ops} operations; expected {PUBLIC_TENANTED_OPS}")
    return payload


def overlay_paths(root: Path) -> list[Path]:
    speakeasy = root / ".speakeasy"
    return [speakeasy / name for name in OVERLAY_NAMES if (speakeasy / name).is_file()]


def overlay_versions(paths: list[Path]) -> set[str]:
    found: set[str] = set()
    for path in paths:
        for match in API_VERSION_DEFAULT_RE.finditer(path.read_text()):
            found.add(match.group(2))
    return found


def pin_overlays(paths: list[Path], version: str) -> None:
    previous = overlay_versions(paths)
    if len(previous) > 1:
        raise SystemExit(f"Tenanted overlays pin mixed Api-Version defaults: {sorted(previous)}")
    old = next(iter(previous), None)
    for path in paths:
        text = path.read_text()
        updated = API_VERSION_DEFAULT_RE.sub(rf"\g<1>{version}\g<3>", text)
        if old and old != version:
            updated = updated.replace(old, version)
        if updated != text:
            path.write_text(updated)
            print(f"pinned {path.relative_to(repo_root())} Api-Version default to {version}")
        else:
            print(f"{path.relative_to(repo_root())} already pins Api-Version {version}")


def pin_workflow(workflow_path: Path, spec_url: str) -> None:
    text = workflow_path.read_text()
    if CUSTOMER_FEED not in text:
        raise SystemExit(f"{workflow_path} is missing the Customer feed {CUSTOMER_FEED}")
    if TENANTED_URL_RE.search(text):
        text = TENANTED_URL_RE.sub(spec_url, text)
    elif spec_url not in text:
        raise SystemExit(f"{workflow_path} has no Tenanted input to pin")
    if FORBIDDEN_TENANTED_FEED in text:
        raise SystemExit(f"{workflow_path} still references {FORBIDDEN_TENANTED_FEED}")
    workflow_path.write_text(text)
    print(f"pinned {workflow_path.relative_to(repo_root())} Tenanted input to {spec_url}")


def resolve(download: bool) -> tuple[str, str, dict | None]:
    version = discover_latest_version(fetch_text(LLMS_URL))
    url = spec_url_for(version)
    spec = load_public_spec(url, version) if download else None
    return version, url, spec


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--print-only", action="store_true", help="Discover and print the current public Tenanted release")
    parser.add_argument("--skip-download", action="store_true", help="Discover the version without fetching the spec body")
    args = parser.parse_args(argv)

    version, url, spec = resolve(download=not args.skip_download)
    print(f"current public Tenanted release: {version}")
    print(f"public Tenanted spec: {url}")
    if spec is not None:
        print(f"info.version: {spec['info']['version']}")
        print(f"operations: {PUBLIC_TENANTED_OPS}")

    if args.print_only:
        return 0

    root = repo_root()
    overlays = overlay_paths(root)
    if not overlays:
        raise SystemExit("no Tenanted overlay found under .speakeasy/")
    pin_workflow(root / ".speakeasy" / "workflow.yaml", url)
    pin_overlays(overlays, version)

    workflow_text = (root / ".speakeasy" / "workflow.yaml").read_text()
    if CUSTOMER_FEED not in workflow_text:
        raise SystemExit("Customer feed changed unexpectedly")
    if url not in workflow_text:
        raise SystemExit("workflow.yaml was not pinned to the discovered public Tenanted spec")
    pinned = overlay_versions(overlays)
    if pinned != {version}:
        raise SystemExit(f"overlay Api-Version default is {sorted(pinned)}; expected {version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

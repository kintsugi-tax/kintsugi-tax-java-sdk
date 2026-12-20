#!/usr/bin/env python3
"""Fail if generated output.yaml drifts from the developer-docs public surface.

developer-docs is authoritative. Vendored allowlists live in scripts/allowlists/
because this SDK repo is generated independently. Partner-only Tenanted
operations are excluded with the same rule as developer-docs/lib/partner-surface.mjs.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover - CI installs PyYAML
    raise SystemExit("PyYAML is required: pip install pyyaml") from exc

HTTP_METHODS = {"get", "post", "put", "patch", "delete", "head", "options", "trace"}
TENANTED_FEED_RE = re.compile(
    r"https://docs\.trykintsugi\.com/reference/tenanted-\d{4}-\d{2}-\d{2}\.json"
)
CUSTOMER_FEED = "https://api-doc.trykintsugi.com/openapi.json"
FORBIDDEN_TENANTED_FEED = "https://api-doc.trykintsugi.com/tenanted/openapi.json"
PUBLIC_TENANTED_COUNT = 79
PUBLIC_CUSTOMER_COUNT = 55

# Same partner concepts as developer-docs/lib/partner-surface.mjs.
_TERM = re.compile(r"(?:^|-)(?:portfolios?|resellers?|partners?|white-labels?)(?:-|$)")


class _Loader(yaml.SafeLoader):
    """Keep date-like scalars as strings (Api-Version defaults, spec versions)."""


_Loader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def _normalize(name: str) -> str:
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", str(name))
    text = text.lower().replace("whitelabel", "white-label")
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def names_partner_concept(name: str) -> bool:
    return bool(_TERM.search(_normalize(name)))


def is_partner_surface(path: str, tags: list[str] | None = None) -> bool:
    tags = tags or []
    if any(names_partner_concept(tag) for tag in tags):
        return True
    return any(segment and names_partner_concept(segment) for segment in path.split("/"))


def load_allowlist(path: Path) -> set[tuple[str, str]]:
    data = json.loads(path.read_text())
    ops = set()
    for entry in data:
        ops.add((entry["method"].lower(), entry["path"]))
    return ops


def load_spec(path: Path) -> dict:
    text = path.read_text()
    if path.suffix.lower() == ".json":
        return json.loads(text)
    loaded = yaml.load(text, Loader=_Loader)
    if not isinstance(loaded, dict):
        raise SystemExit(f"{path} is not an OpenAPI document")
    return loaded


def iter_operations(spec: dict):
    for path, item in (spec.get("paths") or {}).items():
        if not isinstance(item, dict):
            continue
        path_tags = item.get("tags") if isinstance(item.get("tags"), list) else []
        for method, operation in item.items():
            if method.lower() not in HTTP_METHODS or not isinstance(operation, dict):
                continue
            tags = operation.get("tags") if isinstance(operation.get("tags"), list) else path_tags
            yield method.lower(), path, [str(tag) for tag in tags]


def workflow_includes_tenanted(workflow_path: Path) -> bool:
    if not workflow_path.exists():
        return False
    text = workflow_path.read_text()
    if FORBIDDEN_TENANTED_FEED in text:
        return True
    return bool(TENANTED_FEED_RE.search(text) or "modelNamespace: tenanted" in text)


def public_tenanted_allowlist(tenanted: set[tuple[str, str]], spec: dict | None) -> set[tuple[str, str]]:
    """Drop partner-only allowlist entries.

    Allowlist JSON has method+path only. Path segments are enough for the
    partner-surface rule; tags from output.yaml are applied when present.
    """
    public = set()
    tags_by_op = {}
    if spec is not None:
        for method, path, tags in iter_operations(spec):
            tags_by_op[(method, path)] = tags
    for method, path in tenanted:
        tags = tags_by_op.get((method, path), [])
        if is_partner_surface(path, tags):
            continue
        public.add((method, path))
    return public


def check(
    output_path: Path,
    customer_allowlist_path: Path,
    tenanted_allowlist_path: Path,
    workflow_path: Path,
    require_tenanted: bool | None = None,
) -> list[str]:
    errors: list[str] = []
    spec = load_spec(output_path)
    customer = load_allowlist(customer_allowlist_path)
    tenanted = load_allowlist(tenanted_allowlist_path)
    generated = {(method, path): tags for method, path, tags in iter_operations(spec)}

    if require_tenanted is None:
        require_tenanted = workflow_includes_tenanted(workflow_path)

    public_tenanted = public_tenanted_allowlist(tenanted, spec)
    allowed = set(customer) | public_tenanted

    extras = []
    partner_hits = []
    for (method, path), tags in sorted(generated.items()):
        if path.startswith("/v1/"):
            if (method, path) not in customer:
                extras.append(f"{method.upper()} {path}")
            continue
        if is_partner_surface(path, tags):
            partner_hits.append(f"{method.upper()} {path}")
            continue
        if (method, path) not in public_tenanted:
            extras.append(f"{method.upper()} {path}")

    missing_customer = sorted(
        f"{method.upper()} {path}" for method, path in customer if (method, path) not in generated
    )

    tenanted_present = any(not path.startswith("/v1/") for _, path in generated)
    missing_tenanted = []
    if require_tenanted or tenanted_present:
        missing_tenanted = sorted(
            f"{method.upper()} {path}"
            for method, path in public_tenanted
            if (method, path) not in generated
        )

    if extras:
        errors.append("operations not in the public developer-docs surface:")
        errors.extend(f"  extra {item}" for item in extras)
    if partner_hits:
        errors.append("partner-only operations must stay out of the public SDK:")
        errors.extend(f"  partner {item}" for item in partner_hits)
    if missing_customer:
        errors.append("documented customer operations disappeared from output.yaml:")
        errors.extend(f"  missing {item}" for item in missing_customer)
    if missing_tenanted:
        errors.append("documented public Tenanted operations missing from output.yaml:")
        errors.extend(f"  missing {item}" for item in missing_tenanted)

    customer_count = sum(1 for _, path in generated if path.startswith("/v1/"))
    tenanted_count = sum(1 for _, path in generated if not path.startswith("/v1/"))

    if len(customer) != PUBLIC_CUSTOMER_COUNT:
        errors.append(
            f"vendored customer allowlist has {len(customer)} operations; expected {PUBLIC_CUSTOMER_COUNT}"
        )
    if require_tenanted or tenanted_present:
        if len(public_tenanted) != PUBLIC_TENANTED_COUNT:
            errors.append(
                f"public Tenanted allowlist has {len(public_tenanted)} operations after partner exclusion; "
                f"expected {PUBLIC_TENANTED_COUNT}"
            )
        if tenanted_count != PUBLIC_TENANTED_COUNT and not missing_tenanted and not extras and not partner_hits:
            errors.append(
                f"output.yaml has {tenanted_count} Tenanted operations; expected {PUBLIC_TENANTED_COUNT}"
            )

    if not errors:
        print(
            f"output.yaml matches the public surface: {customer_count} customer operations, "
            f"{tenanted_count} Tenanted operations"
        )
        print(f"allowed union size: {len(allowed)}")
    return errors


def main(argv: list[str] | None = None) -> int:
    repo = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=repo / "output.yaml")
    parser.add_argument(
        "--customer-allowlist",
        type=Path,
        default=repo / "scripts" / "allowlists" / "customer-endpoints.json",
    )
    parser.add_argument(
        "--tenanted-allowlist",
        type=Path,
        default=repo / "scripts" / "allowlists" / "tenanted-endpoints.json",
    )
    parser.add_argument("--workflow", type=Path, default=repo / ".speakeasy" / "workflow.yaml")
    parser.add_argument(
        "--require-tenanted",
        action="store_true",
        help="Require the 79 public Tenanted operations even if the workflow file is absent",
    )
    parser.add_argument(
        "--customer-only",
        action="store_true",
        help="Do not require Tenanted operations (used for fixtures of the pre-Tenanted SDK)",
    )
    args = parser.parse_args(argv)

    require_tenanted: bool | None
    if args.customer_only:
        require_tenanted = False
    elif args.require_tenanted:
        require_tenanted = True
    else:
        require_tenanted = None

    errors = check(
        output_path=args.output,
        customer_allowlist_path=args.customer_allowlist,
        tenanted_allowlist_path=args.tenanted_allowlist,
        workflow_path=args.workflow,
        require_tenanted=require_tenanted,
    )
    if errors:
        print("output.yaml failed the developer-docs public surface check:", file=sys.stderr)
        for line in errors:
            print(line, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

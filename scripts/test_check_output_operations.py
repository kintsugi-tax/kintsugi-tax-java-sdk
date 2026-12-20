#!/usr/bin/env python3
"""Fixture tests for scripts/check_output_operations.py."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_output_operations import check, is_partner_surface

REPO = Path(__file__).resolve().parents[1]
CUSTOMER = REPO / "scripts" / "allowlists" / "customer-endpoints.json"
TENANTED = REPO / "scripts" / "allowlists" / "tenanted-endpoints.json"
WORKFLOW = REPO / ".speakeasy" / "workflow.yaml"


def _write_spec(path: Path, operations: list[tuple[str, str, list[str]]]) -> None:
    paths: dict = {}
    for method, op_path, tags in operations:
        paths.setdefault(op_path, {})[method] = {"tags": tags, "responses": {"200": {"description": "ok"}}}
    path.write_text(json.dumps({"openapi": "3.1.0", "info": {"title": "t", "version": "1"}, "paths": paths}))


def _customer_ops() -> list[tuple[str, str, list[str]]]:
    data = json.loads(CUSTOMER.read_text())
    return [(entry["method"].lower(), entry["path"], ["Customer"]) for entry in data]


def _tenanted_ops() -> list[tuple[str, str, list[str]]]:
    data = json.loads(TENANTED.read_text())
    return [(entry["method"].lower(), entry["path"], ["Tenanted"]) for entry in data]


class PartnerSurfaceTests(unittest.TestCase):
    def test_partner_rule_matches_developer_docs(self) -> None:
        self.assertTrue(is_partner_surface("/portfolio/summary", []))
        self.assertTrue(is_partner_surface("/public/white-label-hosts/{host}", ["White-Label Hosts (Public)"]))
        self.assertTrue(is_partner_surface("/things", ["Portfolio Reseller"]))
        self.assertFalse(is_partner_surface("/organizations", ["Organizations"]))
        self.assertFalse(is_partner_surface("/partnership-terms", []))
        self.assertFalse(is_partner_surface("/products", ["Products"]))


class SurfaceCheckTests(unittest.TestCase):
    def test_current_customer_output_passes_when_tenanted_is_not_required(self) -> None:
        errors = check(
            output_path=REPO / "output.yaml",
            customer_allowlist_path=CUSTOMER,
            tenanted_allowlist_path=TENANTED,
            workflow_path=WORKFLOW,
            require_tenanted=False,
        )
        # After local generation this file may already include Tenanted ops.
        # Customer-only mode still requires every documented customer operation
        # and rejects extras.
        self.assertEqual(errors, [])

    def test_union_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "ok.json"
            _write_spec(spec, _customer_ops() + _tenanted_ops())
            errors = check(spec, CUSTOMER, TENANTED, WORKFLOW, require_tenanted=True)
            self.assertEqual(errors, [])

    def test_extra_operation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "extra.json"
            ops = _customer_ops() + _tenanted_ops() + [("get", "/billing/invoices", ["Billing"])]
            _write_spec(spec, ops)
            errors = check(spec, CUSTOMER, TENANTED, WORKFLOW, require_tenanted=True)
            self.assertTrue(any("GET /billing/invoices" in line for line in errors))

    def test_missing_customer_operation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "missing.json"
            ops = _customer_ops()[1:] + _tenanted_ops()
            _write_spec(spec, ops)
            errors = check(spec, CUSTOMER, TENANTED, WORKFLOW, require_tenanted=True)
            self.assertTrue(any("documented customer operations disappeared" in line for line in errors))

    def test_partner_operation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "partner.json"
            ops = _customer_ops() + _tenanted_ops() + [("get", "/portfolio/summary", ["Portfolio"])]
            _write_spec(spec, ops)
            errors = check(spec, CUSTOMER, TENANTED, WORKFLOW, require_tenanted=True)
            self.assertTrue(any("partner-only" in line for line in errors))

    def test_missing_tenanted_operations_fail_when_required(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "customer-only.json"
            _write_spec(spec, _customer_ops())
            errors = check(spec, CUSTOMER, TENANTED, WORKFLOW, require_tenanted=True)
            self.assertTrue(any("Tenanted operations missing" in line for line in errors))


if __name__ == "__main__":
    unittest.main()

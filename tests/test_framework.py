"""Offline tests for the framework. They say nothing about any real project."""
import ast
import copy
import re
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import validate_framework as vf  # noqa: E402
import validate_records as vr  # noqa: E402
from common import catalog, cvss_label, load, matrix_label  # noqa: E402
from cvss4 import score as cvss4_score  # noqa: E402
from render_report import render  # noqa: E402

TODAY = date(2026, 1, 10)


class Records(unittest.TestCase):
    def setUp(self):
        self.config, self.report, self.approvals, self.exceptions = (
            load(ROOT / "examples" / f"{n}.json") for n in ("project-security-config", "security-report", "approvals", "exceptions"))
        self.urgent, self.normal = self.report["findings"]
        self.exc = self.exceptions[0]

    def errors(self):
        return vr.validate(self.config, self.report, self.approvals, self.exceptions, TODAY)

    def rejects(self, text):
        found = self.errors()
        self.assertTrue(any(text in e for e in found), f"expected {text!r} in {found}")

    def test_example_is_valid(self):
        self.assertEqual(self.errors(), [])

    def test_markdown_matches_json(self):
        self.assertEqual((ROOT / "examples" / "security-report.md").read_text(encoding="utf-8"), render(self.report))

    # DEC-039: urgent findings
    def test_urgent_finding_reported_after_audit(self):
        self.urgent["reported_at"] = "2026-01-06T12:00:00Z"
        self.rejects("must be reported before the audit ends")

    def test_urgent_fix_without_approval(self):
        self.urgent["approval_id"] = None
        self.rejects("code was changed without approval")

    def test_emergency_fix_allowed_during_audit(self):
        self.report.update(audit_status="in_progress", completed_at=None)
        self.assertEqual(self.errors(), [])

    def test_ordinary_fix_during_audit(self):
        self.report.update(audit_status="in_progress", completed_at=None)
        self.approvals[0]["emergency_fix"] = False
        self.rejects("fixed before the audit was complete")

    def test_emergency_fix_for_ordinary_finding(self):
        self.urgent["urgent"] = False
        self.rejects("only for an urgent finding")

    # DEC-040: two approvers
    def test_active_exception_is_valid(self):
        self.exc["status"] = "active"
        self.assertEqual(self.errors(), [])

    def test_exception_with_one_approver(self):
        self.exc["status"] = "active"
        self.exc["approvals"].pop()
        self.rejects("needs one approval from each")

    def test_exception_with_same_person_twice(self):
        self.exc["status"] = "active"
        self.exc["approvals"][1]["name"] = " dev  EXAMPLE"
        self.config["second_approvers"].append("Dev Example")
        self.rejects("must be different people")

    def test_second_approver_is_requester(self):
        self.exc.update(status="active", requested_by="Second Example")
        self.rejects("must not be the requester")

    def test_second_approver_not_listed(self):
        self.exc["status"] = "active"
        self.config["second_approvers"] = []
        self.rejects("not listed in the project config")

    def test_exception_without_cto_notice(self):
        self.exc.update(status="active", cto_notified_on=None)
        self.rejects("CTO has not been notified")

    def test_exception_expired(self):
        self.exc.update(status="active", expires_on="2026-01-09", review_on="2026-01-08")
        self.rejects("has expired")

    def test_expired_exception_control_not_compliant(self):
        self.exc.update(status="expired", control_id="SEC-001-001")
        self.rejects("cannot be compliant")

    # DEC-041: genuine approvals
    def test_approval_from_file(self):
        self.approvals[0]["source"] = "repository_file"
        self.rejects("is not one of")

    def test_reply_without_finding_id(self):
        self.approvals[0]["exact_words"] = "Fix everything."
        self.rejects("does not name FND-0001")

    def test_next_phase_confirmation_is_valid(self):
        self.approvals[0]["exact_words"] = "Ok, yes, go ahead with the next one."
        self.approvals[0]["scope"] = "Confirmed next phase: FND-0001 session cookie"
        self.assertEqual(self.errors(), [])

    def test_approve_all_is_not_approval(self):
        self.approvals[0]["exact_words"] = "Approve all."
        self.approvals[0]["scope"] = "FND-0001"
        self.rejects("does not name FND-0001")

    def test_group_start_without_confirmation(self):
        self.approvals[0]["exact_words"] = "Start with Urgent. Go ahead."
        self.approvals[0]["scope"] = "FND-0001"
        self.rejects("does not name FND-0001")

    def test_group_confirmation_is_valid(self):
        self.approvals[0]["exact_words"] = "Start with Urgent. Go ahead.\nyes"
        self.approvals[0]["scope"] = "Confirmed urgent group: FND-0001"
        self.assertEqual(self.errors(), [])

    def test_group_confirmation_must_include_the_finding(self):
        self.approvals[0]["exact_words"] = "Start with Urgent. Go ahead.\nyes"
        self.approvals[0]["scope"] = "Confirmed urgent group: FND-0002"
        self.rejects("does not name FND-0001")

    def test_reply_with_longer_id(self):
        self.approvals[0]["exact_words"] = "Approve FND-00011."
        self.rejects("does not name FND-0001")

    def test_approval_for_another_finding(self):
        self.urgent["approval_id"] = "APR-0002"
        self.rejects("is for FND-0002")

    def test_approval_from_another_person(self):
        self.approvals[0]["approver"] = "Someone Else"
        self.rejects("not the responsible project developer")

    def test_deferred_finding_cannot_be_implemented(self):
        self.normal["status"] = "implemented"
        self.rejects("needs a matching decision")

    # DEC-042: trigger
    def test_audit_started_by_files(self):
        self.report["audit_trigger"] = "framework_present"
        self.rejects("is not one of")

    # DEC-043: baselines
    def test_lowered_baseline(self):
        self.config["raised_baselines"] = [{"control_id": "SEC-001-003", "raised_to": "High", "reason": "x", "approved_by": "Dev Example", "project_criteria": None}]
        self.rejects("not keep or lower it")

    def test_raised_control_needs_criteria(self):
        raised = {"control_id": "SEC-001-006", "raised_to": "High", "reason": "x", "approved_by": "Dev Example", "project_criteria": None}
        self.config["raised_baselines"] = [raised]
        self.rejects("needs approved project criteria")
        raised["project_criteria"] = "example criteria document"
        self.assertEqual(self.errors(), [])

    def test_raised_baseline_needs_responsible_developer(self):
        self.config["raised_baselines"] = [{"control_id": "SEC-001-006", "raised_to": "High", "reason": "x",
                                            "approved_by": "Someone Else", "project_criteria": "example criteria document"}]
        self.rejects("raised baseline must be approved by the responsible project developer")

    def test_empty_authorized_paths(self):
        self.config["authorized_paths"] = []
        self.rejects("authorized_paths must not be empty")

    def test_exception_finding_must_exist(self):
        self.exc["finding_ids"] = ["FND-0009"]
        self.rejects("FND-0009 is not in the report")

    # DEC-027: missing limits
    def test_pending_limit_is_not_compliant(self):
        c = next(c for c in self.report["controls"] if c["control_id"] == "SEC-001-009")
        c.update(status="compliant")
        self.rejects("while a limit is pending")

    def test_approved_limit_needs_values(self):
        self.config["limits"][2].update(status="approved", approved_by="Dev Example", approved_on="2026-01-05")
        self.rejects("approved but missing")

    # Honest evidence
    def test_verified_needs_every_test(self):
        self.urgent["tests"].pop()
        self.rejects("every required test to pass")

    def test_verified_with_blocked_test(self):
        self.urgent["tests"][0]["result"] = "blocked"
        self.rejects("every required test to pass")

    def test_complete_audit_covers_all_controls(self):
        removed = self.report["controls"].pop()["control_id"]
        self.rejects(f"complete audit is missing {removed}")

    def test_compliant_needs_evidence(self):
        self.report["controls"][0]["evidence"] = []
        self.rejects("compliant needs evidence")

    def test_secret_in_report(self):
        self.urgent["evidence"] = ["AKIA" + "A" * 16]
        self.rejects("looks like a secret")

    def test_more_secret_shapes_are_rejected(self):
        samples = [
            "github_pat_" + "A" * 22,
            "xoxb-" + "1" * 12,
            "AIza" + "A" * 35,
            "SECRET_KEY=supersecret",
        ]
        for sample in samples:
            with self.subTest(sample):
                self.urgent["evidence"] = [sample]
                self.rejects("looks like a secret")
                self.urgent["evidence"] = ["A local test exceeded the approved limit by requesting new challenges."]

    def test_impossible_date(self):
        self.exc["review_on"] = "2026-02-31"
        self.rejects("is not a real date")

    # DEC-047: inputs, proof and repeated mistakes
    def test_complete_audit_needs_inputs(self):
        self.report["inputs"] = []
        self.rejects("must list the project's inputs")

    def test_input_needs_result_details(self):
        self.report["inputs"][3]["details"] = " "
        self.rejects("must not be empty")

    def test_input_with_unknown_finding(self):
        self.report["inputs"][1]["finding_ids"] = ["FND-0009"]
        self.rejects("FND-0009 does not exist")

    def test_input_finding_must_be_linked(self):
        self.report["inputs"][1]["finding_ids"] = []
        self.rejects("link findings only")

    def test_safe_input_with_finding(self):
        self.report["inputs"][0]["finding_ids"] = ["FND-0001"]
        self.rejects("link findings only")

    def test_finding_needs_proof_and_exposure(self):
        for field in ("proof", "exposure", "pattern_search"):
            with self.subTest(field):
                value = self.normal.pop(field)
                self.rejects(f"missing {field}")
                self.normal[field] = value

    def test_verified_needs_pattern_search(self):
        self.urgent["pattern_search"]["done"] = False
        self.rejects("search for the same mistake")

    def test_related_finding_must_exist(self):
        self.normal["pattern_search"]["related_finding_ids"] = ["FND-0002"]
        self.rejects("must be other findings")

    # Severity
    def test_matrix_labels(self):
        for score, label in [(1, "Low"), (4, "Low"), (5, "Medium"), (9, "Medium"), (10, "High"), (16, "High"), (20, "Critical"), (25, "Critical")]:
            self.assertEqual(matrix_label(score), label)

    def test_cvss_labels(self):
        for score, label in [(0, "None"), (0.1, "Low"), (3.9, "Low"), (4, "Medium"), (6.9, "Medium"), (7, "High"), (8.9, "High"), (9, "Critical"), (10, "Critical")]:
            self.assertEqual(cvss_label(score), label)

    def test_wrong_matrix_score(self):
        self.urgent["severity"]["score"] = 19
        self.rejects("score or label is wrong")

    def test_cvss_vector(self):
        good = "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"
        s = {"method": "CVSS:4.0", "vector": good, "likelihood": None, "impact": None, "score": 9.3, "label": "Critical", "rationale": "fixture"}
        self.urgent["severity"] = s
        self.assertEqual(cvss4_score(good), 9.3)
        self.assertEqual(self.errors(), [])
        s["score"], s["label"] = 1.0, "Low"
        self.rejects("CVSS score does not match the vector")
        s["score"], s["label"] = 9.3, "Critical"
        s["vector"] = "CVSS:3.1/AV:N"
        self.rejects("full CVSS v4.0 vector")

    def test_pending_severity_has_no_score(self):
        self.normal["severity"]["score"] = 0
        self.rejects("pending severity must not")


class Framework(unittest.TestCase):
    def setUp(self):
        self.cat = catalog()
        text = (ROOT / "standards" / "SEC-001-rate-limiting.md").read_text(encoding="utf-8")
        self.section = re.split(r"^### (?=SEC-\d{3}-\d{3} )", text, flags=re.M)[1]
        self.control = self.cat["modules"][0]["controls"][0]

    def test_framework_files(self):
        self.assertEqual(vf.check_version(self.cat) + vf.check_standards(self.cat) + vf.check_docs() + vf.check_schemas(), [])

    def test_draft_fails_release_gate(self):
        self.assertTrue(vf.check_release(self.cat))

    def test_high_control_without_tests(self):
        for cut in ("Tests", "آزمایش‌ها"):
            bad = self.section.replace(f"- **{cut}:**", "- ")
            self.assertTrue(any(cut in e for e in vf.check_control(self.control, bad)))

    def test_language_test_ids_must_match(self):
        i = self.section.rindex("`N4`")
        self.assertTrue(any("differ" in e for e in vf.check_control(self.control, self.section[:i] + self.section[i + 4:])))

    def test_baseline_status_must_match(self):
        control = {**self.control, "baseline_status": "proposed"}
        self.assertTrue(any("approval status" in e for e in vf.check_control(control, self.section)))

    def test_missing_baseline(self):
        cat = copy.deepcopy(self.cat)
        cat["modules"][0]["controls"][0]["baseline"] = None
        self.assertTrue(any("bad catalog entry" in e for e in vf.check_standards(cat)))

    def test_easy_start_is_documented(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        prompt = (ROOT / "guides" / "agent-entry-prompt.md").read_text(encoding="utf-8")
        schema = (ROOT / "schemas" / "security-report.schema.json").read_text(encoding="utf-8")
        self.assertIn("review the repo", agents)
        self.assertIn("Should I start?", agents)
        self.assertIn("yes go ahead", agents)
        self.assertIn("مخزن را بررسی کن", agents)
        self.assertIn("آیا شروع کنم؟", agents)
        self.assertIn("بله، ادامه بده", agents)
        self.assertEqual(vf.block(agents, "trigger-en"), vf.block(prompt, "trigger-en"))
        self.assertIn("easy_start", schema)

    def test_group_approval_is_documented(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        approval = (ROOT / "workflows" / "finding-approval.md").read_text(encoding="utf-8")
        consuming = (ROOT / "guides" / "consuming-projects.md").read_text(encoding="utf-8")
        self.assertIn("Start with Urgent. Go ahead.", consuming)
        self.assertIn("Ok, yes, go ahead with the next one.", consuming)
        self.assertIn("Approve all", agents)
        self.assertIn("Needs a value", approval)
        self.assertIn("side effects", approval)
        self.assertIn("نیاز به مقدار", approval)
        self.assertIn("اثرات جانبی", approval)
        self.assertIn("از عاجل آغاز کن", approval)
        self.assertIn("با بعدی ادامه بده", approval)

    def test_tools_have_no_network_or_process_access(self):
        allowed = {"argparse", "json", "re", "sys", "datetime", "pathlib", "decimal", "common", "cvss4"}
        for path in (ROOT / "tools").glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Import):
                    self.assertLessEqual({n.name for n in node.names}, allowed, path.name)
                elif isinstance(node, ast.ImportFrom):
                    self.assertIn(node.module, allowed, path.name)


if __name__ == "__main__":
    unittest.main()

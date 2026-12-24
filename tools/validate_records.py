#!/usr/bin/env python3
"""Check project security records offline.

This checks that records are consistent. It cannot prove that an approval was
really given; a person must confirm that.
"""
import argparse
import re
import sys
from datetime import date, datetime

from common import LEVELS, ROOT, check_schema, controls, cvss_label, load, matrix_label
from cvss4 import score as cvss4_score

SECRET = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|\bAKIA[0-9A-Z]{16}\b"
    r"|\bgh[pousr]_[A-Za-z0-9]{30,}"
    r"|\bgithub_pat_[A-Za-z0-9_]{20,}"
    r"|\bxox[baprs]-[A-Za-z0-9-]{10,}"
    r"|\bAIza[0-9A-Za-z_-]{35}\b"
    r"|\beyJ[\w-]{10,}\.[\w-]{10,}\."
    r"|\bsk[-_][A-Za-z0-9_-]{20,}"
    r"|\b(?:SECRET_KEY|API_KEY|PRIVATE_KEY|ACCESS_TOKEN|AUTH_TOKEN)\s*[:=]\s*['\"]?[^\s'\"]{8,}",
    re.I)
CVSS4 = re.compile(
    r"^CVSS:4\.0/AV:[NALP]/AC:[LH]/AT:[NP]/PR:[NLH]/UI:[NPA]/VC:[HLN]/VI:[HLN]/VA:[HLN]"
    r"/SC:[HLN]/SI:[HLN]/SA:[HLN](/[A-Z]{1,3}:[A-Za-z]+)*$")


def when(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def same(a, b):
    return " ".join(a.split()).casefold() == " ".join(b.split()).casefold()


def duplicates(items, key):
    seen, errors = set(), []
    for item in items:
        if item[key] in seen:
            errors.append(f"{item[key]}: duplicate ID")
        seen.add(item[key])
    return errors


def dates_ok(value, where="$"):
    """The schemas check the shape of dates; this checks that they exist."""
    errors = []
    if isinstance(value, dict):
        for k, v in value.items():
            errors += dates_ok(v, f"{where}.{k}")
            if isinstance(v, str) and k.endswith(("_at", "_on")):
                try:
                    when(v) if k.endswith("_at") else date.fromisoformat(v)
                except ValueError:
                    errors.append(f"{where}.{k}: {v!r} is not a real date")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            errors += dates_ok(v, f"{where}[{i}]")
    return errors


def check_config(config, known):
    errors = duplicates(config["limits"], "limit_id")
    if not config["authorized_paths"]:
        errors.append("authorized_paths must not be empty")
    dev = config["responsible_developer"]
    for lim in config["limits"]:
        name = f"{lim['limit_id']} ({lim['operation']})"
        if lim["control_id"] not in known:
            errors.append(f"{name}: unknown control {lim['control_id']}")
        if lim["status"] == "approved":
            needed = ["counting_unit", "threshold", "window_seconds", "identity_scope", "restriction",
                      "restriction_seconds", "reset_conditions", "limiter_failure_behavior", "approved_by", "approved_on"]
            missing = [k for k in needed if lim[k] in (None, "", [])]
            if missing:
                errors.append(f"{name}: approved but missing {', '.join(missing)}")
            if lim["limiter_failure_behavior"] == "fallback" and not lim["failure_notes"]:
                errors.append(f"{name}: describe the fallback in failure_notes")
            dev = config["responsible_developer"]
            if lim["approved_by"] and not (dev and same(lim["approved_by"], dev)):
                errors.append(f"{name}: must be approved by the responsible project developer")
        elif lim["approved_by"] or lim["approved_on"]:
            errors.append(f"{name}: pending limit must not name an approval")
    for r in config["raised_baselines"]:
        if r["control_id"] not in known:
            errors.append(f"raised baseline: unknown control {r['control_id']}")
        elif LEVELS.index(r["raised_to"]) <= LEVELS.index(known[r["control_id"]]["baseline"]):
            errors.append(f"{r['control_id']}: a project may raise a baseline, not keep or lower it")
        if not (dev and same(r["approved_by"], dev)):
            errors.append(f"{r['control_id']}: raised baseline must be approved by the responsible project developer")
    return errors


def check_severity(f):
    s, name, errors = f["severity"], f["finding_id"], []
    if s["method"] == "pending":
        if any(s[k] is not None for k in ("score", "label", "vector", "likelihood", "impact")):
            errors.append(f"{name}: pending severity must not have a score, label or metrics")
    elif s["method"] == "risk_matrix":
        if s["likelihood"] is None or s["impact"] is None or s["vector"] is not None:
            errors.append(f"{name}: risk matrix needs likelihood and impact, and no vector")
        elif s["score"] != s["likelihood"] * s["impact"] or s["label"] != matrix_label(s["score"]):
            errors.append(f"{name}: risk matrix score or label is wrong")
    else:
        if not s["vector"] or not CVSS4.match(s["vector"]):
            errors.append(f"{name}: needs a full CVSS v4.0 vector")
        if s["likelihood"] is not None or s["impact"] is not None:
            errors.append(f"{name}: CVSS severity must not use matrix values")
        if s["score"] is None or s["score"] > 10 or s["label"] != cvss_label(s["score"]):
            errors.append(f"{name}: CVSS score or label is wrong")
        elif s["vector"] and CVSS4.match(s["vector"]):
            try:
                expected = cvss4_score(s["vector"])
            except ValueError:
                errors.append(f"{name}: needs a full CVSS v4.0 vector")
            else:
                if s["score"] != expected:
                    errors.append(f"{name}: CVSS score does not match the vector")
    return errors


def names_id(text, subject_id):
    return bool(re.search(rf"(?<![\w-]){re.escape(subject_id)}(?![\w-])", text or ""))


def group_confirmation(approval):
    words = approval["exact_words"]
    lowered = words.casefold()
    vague = ("fix everything", "approve all", "fix all", "همه را اصلاح", "همه را تأیید", "همه را تایید")
    if any(v in lowered or v in words for v in vague):
        return False
    groups = (
        "urgent", "fix next", "later", "next one", "next phase", "this topic", "topic",
        "عاجل", "اصلاح بعدی", "بعداً", "بعدا", "بعدی", "موضوع",
    )
    if not any(g in lowered or g in words for g in groups):
        return False
    if not re.search(r"(?<![\w])(yes|بله)(?![\w])", words, re.I):
        return False
    return names_id(approval.get("scope", ""), approval["subject_id"])


def check_approvals(approvals, config):
    errors = duplicates(approvals, "approval_id")
    dev = config["responsible_developer"]
    for a in approvals:
        name = a["approval_id"]
        if not (dev and same(a["approver"], dev)):
            errors.append(f"{name}: approver is not the responsible project developer")
        if not names_id(a["exact_words"], a["subject_id"]) and not group_confirmation(a):
            errors.append(f"{name}: the reply does not name {a['subject_id']} or confirm a listed topic or phase that includes it")
        if a["subject_type"] == "finding" and not re.fullmatch(r"FND-\d{4}", a["subject_id"]):
            errors.append(f"{name}: finding approval needs a finding ID")
        if a["emergency_fix"] and a["subject_type"] != "finding":
            errors.append(f"{name}: only a finding can have an emergency fix")
    return errors


def check_exceptions(exceptions, config, known, today):
    errors = duplicates(exceptions, "exception_id")
    dev = config["responsible_developer"]
    for e in exceptions:
        name = e["exception_id"]
        if e["control_id"] not in known:
            errors.append(f"{name}: unknown control {e['control_id']}")
        if e["review_on"] > e["expires_on"]:
            errors.append(f"{name}: review date must not be after expiry")
        if e["status"] != "active":
            continue
        roles = {a["role"]: a for a in e["approvals"]}
        if len(e["approvals"]) != 2 or len(roles) != 2:
            errors.append(f"{name}: needs one approval from each of the two roles")
        else:
            first, second = roles["responsible_developer"], roles["second_approver"]
            if not (dev and same(first["name"], dev)):
                errors.append(f"{name}: first approver is not the responsible project developer")
            if same(first["name"], second["name"]):
                errors.append(f"{name}: the two approvers must be different people")
            if same(second["name"], e["requested_by"]):
                errors.append(f"{name}: the second approver must not be the requester")
            if not any(same(second["name"], n) for n in config["second_approvers"]):
                errors.append(f"{name}: second approver is not listed in the project config")
        if not e["cto_notified_on"]:
            errors.append(f"{name}: the CTO has not been notified")
        if date.fromisoformat(e["expires_on"]) < today:
            errors.append(f"{name}: has expired; mark it expired and the control noncompliant")
    return errors


def check_inputs(report):
    errors = duplicates(report["inputs"], "input_id")
    findings = {f["finding_id"] for f in report["findings"]}
    if report["audit_status"] == "complete" and not report["inputs"]:
        errors.append("complete audit must list the project's inputs")
    for i in report["inputs"]:
        if (i["result"] == "finding") != bool(i["finding_ids"]):
            errors.append(f"{i['input_id']}: link findings only, and always, when the result is finding")
        errors += [f"{i['input_id']}: {f} does not exist" for f in i["finding_ids"] if f not in findings]
    for f in report["findings"]:
        related = f["pattern_search"]["related_finding_ids"]
        if any(r == f["finding_id"] or r not in findings for r in related):
            errors.append(f"{f['finding_id']}: related findings must be other findings in this report")
        if f["status"] == "verified" and not f["pattern_search"]["done"]:
            errors.append(f"{f['finding_id']}: search for the same mistake before marking it verified")
    return errors


def check_report(report, config, approvals, exceptions, known):
    errors = duplicates(report["controls"], "control_id") + duplicates(report["findings"], "finding_id")
    errors += check_inputs(report)
    if report["project_id"] != config["project_id"]:
        errors.append("report and config are for different projects")
    if report["framework_version"] != config["framework_version"]:
        errors.append("report and config use different framework versions")
    done = report["audit_status"] == "complete"
    if done != (report["completed_at"] is not None):
        errors.append("completed_at must be set only when the audit is complete")
    if done and report["completed_at"] and when(report["completed_at"]) < when(report["started_at"]):
        errors.append("audit ends before it starts")
    assessed = {c["control_id"] for c in report["controls"]}
    if done and set(known) - assessed:
        errors.append(f"complete audit is missing {', '.join(sorted(set(known) - assessed))}")
    pending = {x["control_id"] for x in config["limits"] if x["status"] == "pending"}
    raised = {r["control_id"]: r for r in config["raised_baselines"]}
    linked = {c for f in report["findings"] for c in f["control_ids"]}
    for c in report["controls"]:
        cid = c["control_id"]
        if cid not in known:
            errors.append(f"{cid}: unknown control")
            continue
        if c["status"] == "compliant":
            if not c["evidence"]:
                errors.append(f"{cid}: compliant needs evidence")
            if cid in pending:
                errors.append(f"{cid}: cannot be compliant while a limit is pending")
            r = raised.get(cid)
            if r and r["raised_to"] in LEVELS[2:] and known[cid]["baseline"] in LEVELS[:2] and not r["project_criteria"]:
                errors.append(f"{cid}: raised control needs approved project criteria")
            if any(cid in f["control_ids"] and f["status"] != "verified" for f in report["findings"]):
                errors.append(f"{cid}: cannot be compliant with an open finding")
        elif c["status"] == "noncompliant":
            if cid not in linked:
                errors.append(f"{cid}: noncompliant needs a linked finding")
        elif not c["reason"]:
            errors.append(f"{cid}: {c['status']} needs a reason")
    by_id = {a["approval_id"]: a for a in approvals}
    want = {"approved": "approved", "implemented": "approved", "verified": "approved",
            "rejected": "rejected", "deferred": "deferred"}
    for f in report["findings"]:
        name = f["finding_id"]
        errors += check_severity(f)
        errors += [f"{name}: unknown control {c}" for c in f["control_ids"] if c not in known]
        errors += [f"{name}: {c} is not in the assessed controls" for c in f["control_ids"] if c in known and c not in assessed]
        if f["urgent"] and done and report["completed_at"] and when(f["reported_at"]) >= when(report["completed_at"]):
            errors.append(f"{name}: urgent finding must be reported before the audit ends")
        a = by_id.get(f["approval_id"])
        if f["approval_id"] and not a:
            errors.append(f"{name}: approval {f['approval_id']} does not exist")
        if a and a["subject_id"] != name:
            errors.append(f"{name}: {a['approval_id']} is for {a['subject_id']}")
        if a and when(a["decided_at"]) < when(f["reported_at"]):
            errors.append(f"{name}: approval is earlier than the finding")
        if f["status"] in want and not (a and a["decision"] == want[f["status"]]):
            errors.append(f"{name}: status {f['status']} needs a matching decision")
        if f["changes"] and not (a and a["decision"] == "approved"):
            errors.append(f"{name}: code was changed without approval")
        early = a and a["emergency_fix"]
        if early and not f["urgent"]:
            errors.append(f"{name}: emergency fix is only for an urgent finding")
        if (f["changes"] or f["status"] in ("implemented", "verified")) and not done and not early:
            errors.append(f"{name}: fixed before the audit was complete")
        if f["status"] == "verified":
            results = {}
            for t in f["tests"]:
                results.setdefault(t["test_id"], []).append(t["result"])
            missing = [t for t in f["required_tests"] if set(results.get(t, [])) != {"pass"}]
            if missing or any(t["result"] != "pass" for t in f["tests"]):
                errors.append(f"{name}: verified needs every required test to pass")
    ids = {e["exception_id"]: e for e in exceptions}
    errors += [f"{i}: exception does not exist" for i in report["exception_ids"] if i not in ids]
    errors += [f"{i}: exception is not listed in the report" for i in ids if i not in report["exception_ids"]]
    findings = {f["finding_id"] for f in report["findings"]}
    for e in exceptions:
        errors += [f"{e['exception_id']}: {fid} is not in the report" for fid in e["finding_ids"] if fid not in findings]
    status = {c["control_id"]: c["status"] for c in report["controls"]}
    for e in exceptions:
        if e["status"] in ("active", "expired") and status.get(e["control_id"]) == "compliant":
            errors.append(f"{e['exception_id']}: a control with a disabled protection cannot be compliant")
    return errors


def validate(config, report=None, approvals=(), exceptions=(), today=None):
    approvals, exceptions, known = list(approvals), list(exceptions), controls()
    parts = [("config", "project-security-config", config)]
    if report is not None:
        parts.append(("report", "security-report", report))
    parts += [(f"approval[{i}]", "approval-record", a) for i, a in enumerate(approvals)]
    parts += [(f"exception[{i}]", "critical-exception", e) for i, e in enumerate(exceptions)]
    errors = []
    for name, schema, value in parts:
        errors += check_schema(value, load(ROOT / "schemas" / f"{schema}.schema.json"), name)
        errors += dates_ok(value, name)
        if SECRET.search(repr(value)):
            errors.append(f"{name}: contains something that looks like a secret")
    if errors:
        return errors
    errors += check_config(config, known) + check_approvals(approvals, config)
    errors += check_exceptions(exceptions, config, known, today or date.today())
    if report is not None:
        errors += check_report(report, config, approvals, exceptions, known)
    return errors


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config", required=True)
    p.add_argument("--report")
    p.add_argument("--approvals")
    p.add_argument("--exceptions")
    a = p.parse_args()
    config = load(a.config)
    errors = validate(config, load(a.report) if a.report else None,
                      load(a.approvals) if a.approvals else [], load(a.exceptions) if a.exceptions else [])
    for e in errors:
        print("ERROR", e)
    if not errors:
        for lim in config["limits"]:
            if lim["status"] == "pending":
                print(f"ASK    {lim['limit_id']} {lim['control_id']}: {lim['operation']} has no approved limit")
        print("OK     records are consistent; a person must still confirm the approvals")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

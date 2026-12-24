#!/usr/bin/env python3
"""Create the bilingual Markdown report from the JSON report."""
import sys
from pathlib import Path

from common import load

STATUS = {"compliant": "مطابق", "noncompliant": "نامطابق", "not_applicable": "مرتبط نیست", "unable_to_verify": "قابل تأیید نیست",
          "proposed": "پیشنهادشده", "approved": "تأییدشده", "rejected": "ردشده", "deferred": "به تعویق افتاده",
          "implemented": "تطبیق‌شده", "verified": "تأیید نهایی", "unresolved": "حل‌نشده",
          "in_progress": "در جریان", "complete": "تکمیل", "finding": "یافته", "safe": "مصون", "not_checked": "بررسی نشده",
          "tested": "آزمایش‌شده", "code_only": "تنها از روی کد", "yes": "بلی", "no": "نخیر", "unknown": "نامعلوم", "pass": "موفق", "fail": "ناموفق", "blocked": "اجرا نشده"}


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").replace("<", "&lt;")


def both(status):
    return f"{status} / {STATUS[status]}"


def items(values):
    return "; ".join(cell(v) for v in values) or "—"


def severity(s):
    if s["method"] == "pending":
        return "pending / در انتظار"
    detail = s["vector"] or f"{s['likelihood']} × {s['impact']}"
    return f"{s['score']} {s['label']} ({s['method']}, {detail})"


def render(r):
    out = [f"# Security report / گزارش امنیتی: {cell(r['report_id'])}", ""]
    if r["synthetic"]:
        out += ["**Synthetic example, not a real project. / نمونهٔ ساختگی است، نه پروژهٔ واقعی.**", ""]
    out += ["This report covers only the controls listed below. It is not a certification. / این گزارش تنها کنترول‌های زیر را پوشش می‌دهد و تصدیق‌نامه نیست.", "",
            "| Field / مورد | Value / مقدار |", "|---|---|"]
    for label, value in [
            ("Project / پروژه", r["project_id"]), ("Framework version / نسخهٔ چارچوب", r["framework_version"]),
            ("Audit status / وضعیت بررسی", both(r["audit_status"])), ("Trigger / دلیل آغاز", f"{r['audit_trigger']} ({r['triggered_by']})"),
            ("Branch and commit / برنچ و کامیت", f"{r['branch']} @ {r['commit']}"),
            ("Uncommitted changes / تغییرات ثبت‌نشده", "yes / بلی" if r["uncommitted_changes"] else "no / نخیر"),
            ("Scope / محدوده", "; ".join(r["authorized_paths"])), ("Excluded / استثنا", "; ".join(r["excluded_paths"]) or "—"),
            ("Stack / تکنالوژی", "; ".join(r["stack"]) or "—"), ("Started / آغاز", r["started_at"]), ("Completed / پایان", r["completed_at"] or "—")]:
        out.append(f"| {label} | {cell(value)} |")
    out += ["", "## Not covered / پوشش داده نشده", ""] + ([f"- {cell(x)}" for x in r["coverage_limitations"]] or ["—"])
    out += ["", "## Controls / کنترول‌ها", "", "| Control / کنترول | Status / وضعیت | Reason or evidence / دلیل یا شواهد |", "|---|---|---|"]
    out += [f"| {c['control_id']} | {both(c['status'])} | {items(([c['reason']] if c['reason'] else []) + c['evidence'])} |" for c in r["controls"]]
    out += ["", "## Inputs / ورودی‌ها", "", "| ID | Input / ورودی | Result / نتیجه | Details / جزئیات |", "|---|---|---|---|"]
    out += [f"| {i['input_id']} | {cell(i['entry_point'])} | {both(i['result'])} | {items(i['finding_ids'] + [i['details']])} |" for i in r["inputs"]]
    out += ["", "## Findings / یافته‌ها", ""]
    for f in r["findings"] or []:
        out += [f"### {f['finding_id']} — {cell(f['title'])}", "",
                f"- **Status / وضعیت:** {both(f['status'])}" + (" — **urgent / عاجل**" if f["urgent"] else ""),
                f"- **Reported / زمان گزارش:** {f['reported_at']}",
                f"- **Controls / کنترول‌ها:** {items(f['control_ids'])}",
                f"- **Severity / شدت:** {severity(f['severity'])}. {cell(f['severity']['rationale'])}",
                f"- **Proof / اثبات:** {both(f['proof']['level'])}. {cell(f['proof']['details'])}",
                f"- **Can be reached / قابل دسترس:** {both(f['exposure']['reachable'])}",
                f"- **Attacker can control it / قابل کنترول توسط مهاجم:** {both(f['exposure']['attacker_controlled'])}",
                f"- **Attacker's gain / دستاورد مهاجم:** {cell(f['exposure']['attacker_gain'])}",
                f"- **Same mistake elsewhere / همان اشتباه در جای دیگر:** search done / جستجو شد: {both('yes' if f['pattern_search']['done'] else 'no')}. {cell(f['pattern_search']['details'])} {items(f['pattern_search']['related_finding_ids'])}",
                f"- **Affected / بخش‌های متأثر:** {items(f['affected'])}", f"- **Evidence / شواهد:** {items(f['evidence'])}",
                f"- **Impact / تأثیر:** {cell(f['impact'])}", f"- **Proposed fix / اصلاح پیشنهادی:** {cell(f['proposed_fix'])}",
                f"- **Required tests / آزمایش‌های لازم:** {items(f['required_tests'])}",
                f"- **Approval record / ثبت تأیید:** {f['approval_id'] or '—'}", f"- **Changes / تغییرات:** {items(f['changes'])}",
                "- **Test results / نتایج آزمایش:** " + ("; ".join(f"{cell(t['test_id'])}: {both(t['result'])} ({cell(t['evidence'])})" for t in f["tests"]) or "—"),
                f"- **Remaining risk / خطر باقی‌مانده:** {cell(f['residual_risk'] or '—')}", ""]
    if not r["findings"]:
        out += ["—", ""]
    out += [f"**Critical exceptions / استثناهای حیاتی:** {items(r['exception_ids'])}", "", "## Remaining risks / خطرهای باقی‌مانده", ""]
    out += [f"- {cell(x)}" for x in r["residual_risks"]] or ["—"]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: render_report.py REPORT.json REPORT.md")
    Path(sys.argv[2]).write_text(render(load(sys.argv[1])), encoding="utf-8")

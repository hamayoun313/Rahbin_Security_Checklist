#!/usr/bin/env python3
"""Check the framework's own files offline. Add --release for the release gate."""
import re
import sys

from common import KEYWORDS, LEVELS, ROOT, catalog, check_schema, load

PERSIAN = re.compile(r"[\u0600-\u06FF]")
EN_ALWAYS = ["Requirement", "Applies when", "Audit", "Project settings"]
FA_ALWAYS = ["نیازمندی", "زمان کاربرد", "بررسی", "تنظیمات پروژه"]
EN_HIGH, FA_HIGH = ["Implementation", "Tests"], ["تطبیق", "آزمایش‌ها"]


def block(text, name):
    m = re.search(rf"<!-- {name}:start -->\n(.*?)\n<!-- {name}:end -->", text, re.S)
    return m.group(1) if m else None


def check_control(control, title_and_body):
    cid, errors = control["id"], []
    heading, _, body = title_and_body.partition("\n")
    if " / " not in heading or not PERSIAN.search(heading):
        errors.append(f"{cid}: title is not bilingual")
    m = re.search(r"\*\*Baseline / سطح پایه:\*\* (\w+) \((\w+) / ", body)
    if not m or m.groups() != (control["baseline"], control["baseline_status"]):
        errors.append(f"{cid}: baseline or its approval status does not match the catalog")
    if "\n#### دری\n" not in body or "\n#### English\n" not in body:
        return errors + [f"{cid}: needs English and Dari sections"]
    english, dari = body.split("\n#### دری\n", 1)
    high = control["baseline"] in LEVELS[2:]
    for part, labels, lang in [(english, EN_ALWAYS + (EN_HIGH if high else []), "English"),
                               (dari, FA_ALWAYS + (FA_HIGH if high else []), "Dari")]:
        errors += [f"{cid}: {lang} is missing '{x}'" for x in labels if f"- **{x}:**" not in part]
    if not PERSIAN.search(dari):
        errors.append(f"{cid}: Dari section has no Dari text")
    tests = [re.findall(r"`([PN]\d+)`", part) for part in (english, dari)]
    if tests[0] != tests[1] or len(set(tests[0])) != len(tests[0]):
        errors.append(f"{cid}: test IDs differ between English and Dari, or repeat")
    if high and not ({"P", "N"} <= {t[0] for t in tests[0]}):
        errors.append(f"{cid}: High and Critical controls need positive and negative tests")
    return errors


def check_standards(cat):
    errors, seen = [], set()
    if [m["id"] for m in cat["modules"]] != [f"SEC-{i:03}" for i in range(1, 22)]:
        errors.append("catalog: expected SEC-001 to SEC-021 in order")
    for m in cat["modules"]:
        if m["status"] not in ("planned", "draft", "approved"):
            errors.append(f"{m['id']}: unknown status")
        if m["status"] == "planned":
            if m["file"] or m["controls"]:
                errors.append(f"{m['id']}: planned module must not have a file or controls")
            continue
        path = ROOT / "standards" / m["file"]
        if not path.is_file():
            errors.append(f"{m['id']}: {m['file']} is missing")
            continue
        parts = re.split(r"^### (?=SEC-\d{3}-\d{3} )", path.read_text(encoding="utf-8"), flags=re.M)[1:]
        sections = {p[:11]: re.split(r"^## ", p, flags=re.M)[0] for p in parts}
        ids = [c["id"] for c in m["controls"]]
        if [p[:11] for p in parts] != ids:
            errors.append(f"{m['id']}: controls in the file and catalog differ")
        for c in m["controls"]:
            if c["id"] in seen or not c["id"].startswith(m["id"] + "-"):
                errors.append(f"{c['id']}: repeated ID or wrong module")
            seen.add(c["id"])
            if c["baseline"] not in LEVELS or c["baseline_status"] not in ("proposed", "approved") or c["status"] not in ("current", "deprecated"):
                errors.append(f"{c['id']}: bad catalog entry")
            elif c["id"] in sections:
                errors += check_control(c, sections[c["id"]])
    return errors


def check_docs():
    errors = []
    for path in sorted(ROOT.rglob("*.md")):
        if "planning" in path.relative_to(ROOT).parts:
            continue
        text, name = path.read_text(encoding="utf-8"), path.relative_to(ROOT)
        if not PERSIAN.search(text) or not re.search(r"[A-Za-z]{4}", PERSIAN.sub("", text)):
            errors.append(f"{name}: must contain English and Dari")
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            target = link.split("#")[0]
            if target and not re.match(r"https?://", link) and not (path.parent / target).exists():
                errors.append(f"{name}: broken link {link}")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    prompt = (ROOT / "guides" / "agent-entry-prompt.md").read_text(encoding="utf-8")
    for lang in ("trigger-en", "trigger-fa"):
        if not block(agents, lang) or block(agents, lang) != block(prompt, lang):
            errors.append(f"{lang}: audit trigger differs between AGENTS.md and the entry prompt")
    return errors


def keywords(schema):
    found = set(schema)
    for child in schema.get("properties", {}).values():
        found |= keywords(child)
    return found | (keywords(schema["items"]) if "items" in schema else set())


def check_schemas():
    errors = []
    pairs = {"project-security-config": "project-security-config", "security-report": "security-report",
             "approval-record": "approval-record", "critical-exception": "critical-exception"}
    for schema_name, template in pairs.items():
        schema = load(ROOT / "schemas" / f"{schema_name}.schema.json")
        extra = keywords(schema) - KEYWORDS
        if extra:
            errors.append(f"{schema_name}: unsupported schema keywords {sorted(extra)}")
        value = load(ROOT / "templates" / f"{template}.json")
        for v in value if isinstance(value, list) else [value]:
            errors += check_schema(v, schema, template)
    return errors


def check_version(cat):
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    first = re.search(r"^## (\S+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    errors = []
    if cat["version"] != version or not first or first.group(1) != version:
        errors.append("VERSION, catalog and changelog do not match")
    for module in cat["modules"]:
        if not module["file"]:
            continue
        text = (ROOT / "standards" / module["file"]).read_text(encoding="utf-8")
        header = re.search(r"\*\*Version / نسخه:\*\* (\S+)", text)
        if not header or header.group(1) != version:
            errors.append(f"{module['id']}: standard version does not match VERSION")
    return errors


def check_release(cat):
    errors = [f"{m['id']}: status is {m['status']}, not approved" for m in cat["modules"] if m["status"] != "approved"]
    errors += [f"{c['id']}: baseline is not approved" for m in cat["modules"] for c in m["controls"] if c["baseline_status"] != "approved"]
    if "<COMPANY-NAME>" in (ROOT / "README.md").read_text(encoding="utf-8") or "<GITHUB-OWNER>" in (ROOT / "README.md").read_text(encoding="utf-8") \
            or "<REPOSITORY-NAME>" in (ROOT / "README.md").read_text(encoding="utf-8"):
        errors.append("README: replace the placeholders")
    if re.search(r"\| not verified \|", (ROOT / "references" / "source-map.md").read_text(encoding="utf-8")):
        errors.append("source map: some sources are not checked")
    if re.search(r"\| not run \|", (ROOT / "tests" / "agent-scenarios.md").read_text(encoding="utf-8")):
        errors.append("agent scenarios: some have not been run")
    if "draft" in cat["version"]:
        errors.append("version is still a draft")
    return errors


def main():
    cat = catalog()
    errors = check_version(cat) + check_standards(cat) + check_docs() + check_schemas()
    if "--release" in sys.argv[1:]:
        errors += check_release(cat)
    for e in errors:
        print("ERROR", e)
    written = [m["id"] for m in cat["modules"] if m["status"] != "planned"]
    print(f"{'FAILED' if errors else 'OK'}: {len(written)} of {len(cat['modules'])} modules written, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

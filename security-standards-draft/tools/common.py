"""Shared helpers. Standard library only; no network access."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ["Low", "Medium", "High", "Critical"]
TYPES = {"string": str, "boolean": bool, "array": list, "object": dict, "null": type(None)}
# The schema keywords check_schema understands. validate_framework.py rejects any other.
KEYWORDS = {"$schema", "title", "description", "type", "enum", "properties", "required",
            "additionalProperties", "items", "minItems", "minLength", "pattern", "minimum", "maximum"}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def catalog():
    return load(ROOT / "standards" / "catalog.json")


def controls():
    return {c["id"]: c for m in catalog()["modules"] for c in m["controls"] if c["status"] == "current"}


def _is(value, name):
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return isinstance(value, TYPES[name])


def check_schema(value, schema, where="$"):
    """Validate value against the JSON Schema subset listed in KEYWORDS."""
    if "enum" in schema and not any(value == e and type(value) is type(e) for e in schema["enum"]):
        return [f"{where}: {value!r} is not one of {schema['enum']}"]
    if "type" in schema:
        names = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_is(value, n) for n in names):
            return [f"{where}: expected {' or '.join(names)}"]
    errors = []
    if isinstance(value, str):
        if len(value.strip()) < schema.get("minLength", 0):
            errors.append(f"{where}: must not be empty")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{where}: {value!r} has the wrong format")
    elif _is(value, "number"):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{where}: below {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{where}: above {schema['maximum']}")
    elif isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{where}: needs at least {schema['minItems']} item(s)")
        for i, item in enumerate(value):
            errors += check_schema(item, schema.get("items", {}), f"{where}[{i}]")
    elif isinstance(value, dict):
        props = schema.get("properties", {})
        errors += [f"{where}: missing {k}" for k in schema.get("required", []) if k not in value]
        for key, item in value.items():
            if key in props:
                errors += check_schema(item, props[key], f"{where}.{key}")
            elif schema.get("additionalProperties") is False:
                errors.append(f"{where}: unknown field {key}")
    return errors


def matrix_label(score):
    return LEVELS[(score > 4) + (score > 9) + (score > 16)]


def cvss_label(score):
    if score == 0:
        return "None"
    return LEVELS[(score >= 4) + (score >= 7) + (score >= 9)]

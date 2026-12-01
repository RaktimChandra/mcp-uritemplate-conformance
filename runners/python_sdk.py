"""Run the official RFC 6570 vectors against mcp.shared.uri_template (MCP Python SDK).

Usage (from a python-sdk checkout):  uv run python runners/python_sdk.py vectors/spec-examples.json
Emits one JSON line per case: {suite, group, template, expected, got, status}
status: pass | fail | unsupported (InvalidUriTemplate at parse, documented subset) | skipped (assoc/null values)
"""
import json, re, sys
from mcp.shared.uri_template import UriTemplate, InvalidUriTemplate

path = sys.argv[1]
suite = path.rsplit("/", 1)[-1]
for group, g in json.load(open(path)).items():
    raw = g["variables"]
    assoc = {k for k, v in raw.items() if isinstance(v, dict)}
    vars_ = {k: (v if isinstance(v, list) else str(v)) for k, v in raw.items() if v is not None and k not in assoc}
    for tpl, expected in g["testcases"]:
        rec = {"suite": suite, "group": group, "template": tpl, "expected": expected}
        names = set(re.findall(r"[A-Za-z0-9_.]+", " ".join(re.findall(r"\{[+#./;?&]?([^}]*)\}", tpl))))
        if expected is False or names & assoc:
            rec["status"] = "skipped"; print(json.dumps(rec, ensure_ascii=False)); continue
        try:
            t = UriTemplate.parse(tpl)
        except InvalidUriTemplate as e:
            rec.update(status="unsupported", got=str(e)); print(json.dumps(rec, ensure_ascii=False)); continue
        try:
            got = t.expand(vars_)
        except Exception as e:  # noqa: BLE001
            got = f"<{type(e).__name__}: {e}>"
        ok = got in expected if isinstance(expected, list) else got == expected
        rec.update(got=got, status="pass" if ok else "fail")
        print(json.dumps(rec, ensure_ascii=False))

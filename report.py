"""Build results/REPORT.md: per-SDK pass/fail matrix with each failure mapped to its known upstream issue."""
import json, glob, re, collections, pathlib

KNOWN = [  # (predicate on record, label, upstream link) - first match wins; TS-SDK issues unless noted
    (lambda r: "café" in r["template"], "Literal not pct-encoded (RFC 6570 §3.1)",
     {"python": "https://github.com/modelcontextprotocol/python-sdk/issues/3526",
      "typescript": "https://github.com/modelcontextprotocol/typescript-sdk/pull/2828"}),
    (lambda r: re.search(r":\d+", r["template"]), "Prefix modifier {var:N}",
     {"typescript": "https://github.com/modelcontextprotocol/typescript-sdk/issues/3000"}),
    (lambda r: "{;" in r["template"] or "empty_list" in r["template"], "Path-style {;...} / empty list",
     {"typescript": "https://github.com/modelcontextprotocol/typescript-sdk/issues/3182"}),
    (lambda r: re.search(r"\{[+#]", r["template"]) and "%25" in str(r.get("got", "")), "Reserved expansion re-encodes %XX",
     {"typescript": "https://github.com/modelcontextprotocol/typescript-sdk/issues/2920"}),
    (lambda r: "*" in r["template"], "Explode modifier",
     {"typescript": "https://github.com/modelcontextprotocol/typescript-sdk/issues/2892"}),
    (lambda r: "," in r["template"], "Multi-variable expression ignores operator/encoding",
     {"typescript": "https://github.com/modelcontextprotocol/typescript-sdk/issues/2994"}),
    (lambda r: re.search(r"[!'()*]", "".join(r["expected"]) if isinstance(r["expected"], list) else str(r["expected"])) is None
     and re.search(r"%2[1789A]", str(r["expected"])), "Sub-delims !'()* left unencoded",
     {"typescript": "https://github.com/modelcontextprotocol/typescript-sdk/issues/2919"}),
    (lambda r: "{/list}" in r["template"] or "{.list}" in r["template"], "List joined with operator separator (non-explode)",
     {"typescript": "https://github.com/modelcontextprotocol/typescript-sdk/issues/2994"}),
]
out = ["# MCP SDK URI-template conformance (RFC 6570 official vectors)", "",
       "Vectors: [uri-templates/uritemplate-test](https://github.com/uri-templates/uritemplate-test) (spec-examples + extended-tests).",
       "`unsupported` = the SDK rejects the template at parse time (documented subset); `skipped` = associative-array or negative vectors.", ""]
for f in sorted(glob.glob("results/*.jsonl")):
    sdk = pathlib.Path(f).stem
    recs = [json.loads(l) for l in open(f)]
    c = collections.Counter(r["status"] for r in recs)
    out += [f"## {sdk}", "", f"pass **{c['pass']}** · fail **{c['fail']}** · unsupported {c['unsupported']} · skipped {c['skipped']}", ""]
    groups = collections.defaultdict(list)
    lang = "python" if sdk.startswith("python") else "typescript"
    for r in recs:
        if r["status"] != "fail": continue
        for pred, label, links in KNOWN:
            if pred(r): groups[(label, links.get(lang, ""))].append(r); break
        else: groups[("Unclassified", "")].append(r)
    if groups:
        out += ["| Defect class | Failing vectors | Example | Upstream |", "| --- | --- | --- | --- |"]
        for (label, link), rs in sorted(groups.items(), key=lambda kv: -len(kv[1])):
            ex = rs[0]; exp = ex["expected"][0] if isinstance(ex["expected"], list) else ex["expected"]
            out.append(f"| {label} | {len(rs)} | `{ex['template']}` → `{ex['got']}` (want `{exp}`) | {f'[link]({link})' if link else 'not yet reported'} |")
        out.append("")
pathlib.Path("results/REPORT.md").write_text("\n".join(out))
print("\n".join(out))

# MCP SDK URI-template conformance (RFC 6570 official vectors)

Vectors: [uri-templates/uritemplate-test](https://github.com/uri-templates/uritemplate-test) (spec-examples + extended-tests).
`unsupported` = the SDK rejects the template at parse time (documented subset); `skipped` = associative-array or negative vectors.

## python-sdk@77001c9

pass **59** · fail **1** · unsupported 31 · skipped 26

| Defect class | Failing vectors | Example | Upstream |
| --- | --- | --- | --- |
| Literal not pct-encoded (RFC 6570 §3.1) | 1 | `café/{var}` → `café/value` (want `caf%C3%A9/value`) | [link](https://github.com/modelcontextprotocol/python-sdk/issues/3526) |

## typescript-sdk@5ee54ee

pass **47** · fail **44** · unsupported 0 · skipped 26

| Defect class | Failing vectors | Example | Upstream |
| --- | --- | --- | --- |
| Prefix modifier {var:N} | 18 | `{var:3}` → `` (want `val`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/issues/3000) |
| Path-style {;...} / empty list | 8 | `{;x,y}` → `768` (want `;x=1024;y=768`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/issues/3182) |
| Multi-variable expression ignores operator/encoding | 7 | `{x,hello,y}` → `1024,Hello World!,768` (want `1024,Hello%20World%21,768`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/issues/2994) |
| Reserved expansion re-encodes %XX | 4 | `{+id}` → `admin%252F` (want `admin%2F`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/issues/2920) |
| Explode modifier | 3 | `{?list*}` → `?list=red,green,blue` (want `?list=red&list=green&list=blue`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/issues/2892) |
| List joined with operator separator (non-explode) | 2 | `X{.list}` → `X.red.green.blue` (want `X.red,green,blue`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/issues/2994) |
| Sub-delims !'()* left unencoded | 1 | `{hello}` → `Hello%20World!` (want `Hello%20World%21`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/issues/2919) |
| Literal not pct-encoded (RFC 6570 §3.1) | 1 | `café/{var}` → `café/value` (want `caf%C3%A9/value`) | [link](https://github.com/modelcontextprotocol/typescript-sdk/pull/2828) |

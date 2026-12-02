# mcp-uritemplate-conformance

Runs the official RFC 6570 test vectors ([uri-templates/uritemplate-test](https://github.com/uri-templates/uritemplate-test)) against the URI-template engines inside the Model Context Protocol SDKs, and maps every failure to the upstream issue that tracks it.

MCP servers advertise resources as RFC 6570 templates (`resources/templates/list`), and clients expand them, so an engine that expands a template differently from the spec produces URIs the other side cannot read. See [`results/REPORT.md`](results/REPORT.md).

## Current results

| SDK (commit) | Pass | Fail | Rejected at parse (documented subset) |
| --- | --- | --- | --- |
| python-sdk @77001c9 | 59 | 1 | 31 |
| typescript-sdk @5ee54ee | 47 | 44 | 0 |

The Python SDK rejects the RFC features it does not support. The TypeScript SDK accepts every template and expands 44 vectors incorrectly. Each failure class already has an upstream issue or PR (linked in the report), so this repo adds a single regression view, not new bug reports.

**Re-checked 2 Dec 2026:** the released `mcp` 2.3.0 on PyPI gives the same result as python-sdk @77001c9 (59 pass, 1 fail, 31 unsupported, 26 skipped). typescript-sdk `main` is still at 5ee54ee, so its result stands.

## Run it

```bash
# Python SDK (from a python-sdk checkout with `uv sync`)
uv run python runners/python_sdk.py vectors/spec-examples.json  > results/python-sdk@$(git rev-parse --short HEAD).jsonl

# TypeScript SDK (Node 22+; the engine file has no imports)
node --experimental-strip-types runners/typescript_sdk.ts \
  path/to/typescript-sdk/packages/core-internal/src/shared/uriTemplate.ts vectors/spec-examples.json > results/typescript-sdk@<sha>.jsonl

python3 report.py   # regenerates results/REPORT.md
```

## Also in this repo

- `examples_e2e_repro_python.py`: end-to-end repro of python-sdk#3526 through an in-memory `Client` (a template with a Bengali or space literal is listed but unreadable once the URI is percent-encoded).
- `patches/python-sdk-literal-encoding-ref.patch`: a reference fix with tests (319 template tests pass, ruff and pyright clean). Upstream already has a reporter-owned patch for #3526, so this is for study, not for submission.

## Next

Add runners for the Go, Rust, Java, Kotlin, C#, Ruby, PHP and Swift SDKs, and add match-direction vectors (`match(expand(v)) == v`).

AI disclosure: built with Claude assistance; reviewed and run by the author.

## License

MIT for this repo's code and reports ([LICENSE](LICENSE)). The test vectors in `vectors/` are copied from uri-templates/uritemplate-test and stay under their own Apache 2.0 license ([vectors/LICENSE](vectors/LICENSE)).

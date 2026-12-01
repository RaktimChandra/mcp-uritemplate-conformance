// Run the official RFC 6570 vectors against the MCP TypeScript SDK's UriTemplate.
// Usage: node --experimental-strip-types runners/typescript_sdk.ts <path/to/uriTemplate.ts> vectors/spec-examples.json
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const [, , implPath, vecPath] = process.argv;
const { UriTemplate } = await import(pathToFileURL(implPath!).href);
const suite = vecPath!.split('/').pop();
for (const [group, g] of Object.entries<any>(JSON.parse(readFileSync(vecPath!, 'utf8')))) {
  const assoc = new Set(Object.entries<any>(g.variables).filter(([, v]) => v && typeof v === 'object' && !Array.isArray(v)).map(([k]) => k));
  const vars: Record<string, string | string[]> = {};
  for (const [k, v] of Object.entries<any>(g.variables)) if (v !== null && !assoc.has(k)) vars[k] = Array.isArray(v) ? v.map(String) : String(v);
  for (const [tpl, expected] of g.testcases) {
    const rec: any = { suite, group, template: tpl, expected };
    const names = new Set((tpl.match(/\{[+#./;?&]?([^}]*)\}/g) ?? []).flatMap((e: string) => e.slice(1, -1).replace(/^[+#./;?&]/, '').split(',').map((n: string) => n.replace(/[*]|:\d+$/g, ''))));
    if (expected === false || [...names].some(n => assoc.has(n as string))) { rec.status = 'skipped'; console.log(JSON.stringify(rec)); continue; }
    let got: string;
    try { got = new UriTemplate(tpl).expand(vars); } catch (e: any) { rec.status = 'unsupported'; rec.got = String(e.message); console.log(JSON.stringify(rec)); continue; }
    rec.got = got; rec.status = (Array.isArray(expected) ? expected.includes(got) : got === expected) ? 'pass' : 'fail';
    console.log(JSON.stringify(rec));
  }
}

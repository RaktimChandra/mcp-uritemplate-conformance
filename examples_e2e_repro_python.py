"""End-to-end repro: a resource template with a non-ASCII (or space) literal
cannot be read when the client sends the RFC 3986 percent-encoded URI."""
import anyio
from mcp.client import Client
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("demo")

@mcp.resource("notes://খবর/{id}")
def bengali_note(id: str) -> str:
    return f"note {id}"

@mcp.resource("notes://my notes/{id}")
def spaced_note(id: str) -> str:
    return f"spaced {id}"

async def main():
    async with Client(mcp) as client:
        tpls = await client.list_resource_templates()
        print("advertised templates:", [t.uri_template for t in tpls.resource_templates])
        for uri in ["notes://খবর/1", "notes://%E0%A6%96%E0%A6%AC%E0%A6%B0/1",
                    "notes://my notes/2", "notes://my%20notes/2"]:
            try:
                r = await client.read_resource(uri)
                print("OK  ", uri, "->", r.contents[0].text)
            except Exception as e:
                print("FAIL", uri, "->", type(e).__name__, str(e)[:120])

anyio.run(main)

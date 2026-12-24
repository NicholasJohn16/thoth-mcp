from mcp.server.mcpserver import MCPServer
import os
import httpx

thothURL = os.environ["THOTH_URL"]
thothToken = os.environ["THOTH_TOKEN"]

mcp = MCPServer('Thoth')

@mcp.tool()
def ping() -> str:
    return "pong"

@mcp.tool()
async def health() -> dict:
    async with httpx.AsyncClient(base_url=thothURL, timeout=10) as client:
        r = await client.get("/api/health")
        r.raise_for_status()
        return r.json()


if __name__ == "__main__":
    mcp.run()
from mcp.server.mcpserver import MCPServer

mcp = MCPServer('Thoth')

@mcp.tool()
def ping() -> str:
    return "pong1"

if __name__ == "__main__":
    mcp.run()
# Thoth MCP

An MCP for Thoth Social Networks that provides agentic access to features
and functions of the social network.

## Testing

Execute the below to start the MCP inspector:

```
npx @modelcontextprotocol/inspector@latest python server.py
```

## Adding to Claude

Instructions for adding Thoth MCP to claude from within WSL. Add the
following to `claude_desktop_config.json` with your correct paths:

```
{
  "mcpServers": {
    "thoth": {
      "command": "wsl.exe",
      "args": [
        "-e",
        "/usr/bin/python3",
        "/projects/thoth-mcp/server.py"
      ]
    }
  }
}
```

Add to Claude inside WSL:

```
claude mcp add thoth --scope user -- /usr/bin/python3 /projects/thoth-mcp/server.py
```
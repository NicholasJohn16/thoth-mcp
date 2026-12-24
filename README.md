# Thoth MCP

An MCP for Thoth Social Networks that provides agentic access to features
and functions of the social network.

## Add to Docker MCP Toolkit

Build the image from the source:

```
docker build -t thoth-mcp:latest .
```

```
docker mcp profile server add <profile-id> --server file://./thoth.yaml
```

Configure the server with the following values:

```
URL: http://host.docker.internal:8001
thoth.token: your api token
```

Use the internal docker address during development. This can be updated
to the remote address once it launches.

## Adding to Claude

Add Docker MCP Toolkit into Claude Desktop

```
  "mcpServers": {
    "MCP_DOCKER": {
      "command": "docker",
      "args": ["mcp", "gateway", "run", "--profile", "<profile-id>"]
    }
  },
```

Add Docker MCP Toolkit to Claude inside WSL:

```
claude mcp add --scope user MCP_DOCKER -- docker.exe mcp gateway run --profile <profile-id>
```

## Development

Rebuild the docker image on changes

```
docker build -t thoth-mcp:latest .
```

### Updating thoth.yaml

Changes in the yaml file need to be copied into the docker mcp catalog

```
cp thoth.yaml /mnt/c/Users/<username>/.docker/mcp/catalogs/
```

### Testing

Execute the below to start the MCP inspector:

```
npx @modelcontextprotocol/inspector@latest python server.py
```
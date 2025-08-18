# Rescale MCP Server

**For internal Rescale use only**

A Model Context Protocol (MCP) server that provides access to Rescale's Platform API through Claude Desktop and other MCP clients.

## Installation & Usage

### Prerequisites
- **Python 3.11+**: Install from [python.org](https://www.python.org/downloads/) or `brew install python@3.11`
- **Git**: Usually pre-installed on macOS/Linux, or install from [git-scm.com](https://git-scm.com)
- **pip**: Comes with Python installation

### Quick Installation
```bash
# One-line installer (requires prerequisites above)
bash <(curl -s https://raw.githubusercontent.com/rescale/rescale-mcp/main/install-git.sh)

# Or install directly with pip
pip install git+https://github.com/rescale/rescale-mcp.git

# Or install with uv (faster, install uv first: pip install uv)
uv add git+https://github.com/rescale/rescale-mcp.git
```

### Prerequisites
- **Python 3.11+**: `python3 --version`
- **Git**: For repository access
- **pip or uv**: Package manager

### Claude Desktop Setup
1. Get your API token from: https://platform.rescale.com/user/settings/
2. Find your command path by running: `which rescale-mcp-server` (after activating your environment)
3. Add to Claude Desktop config: `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "rescale-api": {
      "command": "REPLACE_WITH_YOUR_PATH_FROM_STEP_2",
      "args": [
        "--token", "REPLACE_WITH_YOUR_API_TOKEN",
        "--base-url", "https://platform.rescale.com/api/v3"
      ]
    }
  }
}
```

**Examples for different installations:**
- **Global pip**: `"command": "rescale-mcp-server"`
- **pyenv**: `"command": "/Users/YOUR_USERNAME/.pyenv/shims/rescale-mcp-server"`

3. Restart Claude Desktop
4. You'll see Rescale API tools available in Claude!

**Available Features:** Job management, file operations, hardware/software catalogs, project billing, and more.

## For Developers

### Development Setup
```bash
# Clone repository
git clone https://github.com/rescale/rescale-mcp.git
cd rescale-mcp

# Create virtual environment and install dependencies
uv venv
source .venv/bin/activate  # On macOS/Linux
uv sync

# Test the MCP server
python tests/mcp_client_test.py
```

### Manual Server Testing
```bash
# Run server directly
python src/rescale_api_mcp_server/server.py --token YOUR_TOKEN --base-url https://platform.rescale.com/api/v3

# HTTP mode for web testing
python src/rescale_api_mcp_server/server.py --token YOUR_TOKEN --base-url https://platform.rescale.com/api/v3 --transport http --port 8000
```

**Requirements:** Python 3.11+, uv package manager, valid Rescale API token

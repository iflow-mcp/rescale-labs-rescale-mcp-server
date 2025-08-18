#!/bin/bash
# Simple Git-Only Installation for Rescale MCP Server
# For internal Rescale use only

set -e

echo "🏢 Installing Rescale MCP Server (Git-Only)..."

# Check repository access
if ! git ls-remote https://github.com/rescale/rescale-mcp.git &>/dev/null; then
    echo "❌ Cannot access internal repository"
    echo "   Contact your manager for access to https://github.com/rescale/rescale-mcp"
    exit 1
fi

echo "✅ Repository access confirmed"

# Check Python version
python_version=$(python3 --version 2>&1 | grep -Po '(?<=Python )\d+\.\d+' || echo "0.0")
required_version="3.11"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python 3.11+ required. Found: $python_version"
    echo "Install with: brew install python@3.11"
    exit 1
fi

echo "✅ Python version OK: $python_version"

# Install from git
echo "📦 Installing from git repository..."
pip install git+https://github.com/rescale/rescale-mcp.git

echo "🎉 Installation complete!"
echo ""
echo "📋 Next steps:"
echo "1. Get your Rescale API token from: https://platform.rescale.com/user/settings/"
echo "2. Add to Claude Desktop config:"
echo ""
echo "Config file: ~/Library/Application Support/Claude/claude_desktop_config.json"
echo ""
echo '{'
echo '  "mcpServers": {'
echo '    "rescale-api": {'
echo '      "command": "rescale-mcp-server",'
echo '      "args": ['
echo '        "--token", "your_token_here",'
echo '        "--base-url", "https://platform.rescale.com/api/v3"'
echo '      ]'
echo '    }'
echo '  }'
echo '}'
echo ""
echo "3. Restart Claude Desktop"
echo "4. You should see Rescale API tools available in Claude!"

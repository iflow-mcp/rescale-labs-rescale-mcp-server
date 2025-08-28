"""
Base class for integration tests.
Handles MCP server startup/teardown.
Requires RESCALE_API_TOKEN environment variable.
"""

import asyncio
import os
import subprocess
import time
from typing import Optional

import pytest
from fastmcp import Client as MCPClient


class BaseIntegrationTest:
    """Base class for integration tests."""

    def setup_method(self):
        """Start MCP server for testing."""
        self.token = os.environ.get("RESCALE_API_TOKEN")
        self.base_url = os.environ.get(
            "RESCALE_BASE_URL",
            "https://platform.rescale.com/api/v3",
        )
        self.server_port = 8001
        self.server_process = None

        if not self.token:
            pytest.skip("RESCALE_API_TOKEN environment variable not set")

        # Start the MCP server in HTTP mode
        self._start_server()

    def teardown_method(self):
        """Stop MCP server."""
        if self.server_process:
            self.server_process.terminate()
            try:
                self.server_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.server_process.kill()

    def _start_server(self):
        """Start MCP server in HTTP mode."""
        cmd = [
            "python",
            "-m",
            "src.rescale_api_mcp_server.server",
            "--token",
            self.token,
            "--base-url",
            self.base_url,
            "--transport",
            "http",
            "--port",
            str(self.server_port),
            "--log-level",
            "ERROR",  # Reduce log noise
        ]
        filtered_cmd: list[str] = [arg for arg in cmd if arg is not None]

        self.server_process = subprocess.Popen(
            filtered_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

        # Wait for server to start
        time.sleep(3)

    @property
    def client_url(self):
        """Get MCP client URL."""
        return f"http://localhost:{self.server_port}/mcp"

    async def async_call_tool(
        self,
        tool_name: str,
        parameters: Optional[dict] = None,
    ) -> dict:
        """Call MCP tool asynchronously."""
        async with MCPClient(self.client_url) as client:
            result = await client.call_tool(tool_name, parameters or {})
            return {"success": True, "content": self._extract_content(result)}

    def call_tool(self, tool_name: str, parameters: Optional[dict] = None) -> dict:
        """Call MCP tool synchronously."""
        return asyncio.run(self.async_call_tool(tool_name, parameters))

    def _extract_content(self, result):
        """Extract content from MCP result."""
        if hasattr(result, "data"):
            return result.data
        elif hasattr(result, "structured_content"):
            return result.structured_content
        elif hasattr(result, "content"):
            return result.content
        else:
            return str(result)

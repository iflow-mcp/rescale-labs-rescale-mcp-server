"""Unit tests for server module."""

from unittest.mock import MagicMock, patch

import httpx

from src.rescale_api_mcp_server.server import (
    create_api_mcp_server,
    create_rescale_client,
)


class TestCreateRescaleClient:
    """Test cases for create_rescale_client function."""

    def test_create_rescale_client_configuration(self):
        """Test that client is configured with correct headers and settings."""
        user_token = "test_token_123"
        base_url = "https://api.rescale.com/v3"

        client = create_rescale_client(user_token, base_url)

        assert isinstance(client, httpx.AsyncClient)
        assert client.headers["Authorization"] == f"Token {user_token}"


class TestCreateApiMcpServer:
    """Test cases for create_api_mcp_server function."""

    @patch("src.rescale_api_mcp_server.server.get_rescale_api_spec")
    @patch("src.rescale_api_mcp_server.server.filter_experimental_tools")
    @patch("src.rescale_api_mcp_server.server.FastMCP")
    def test_create_api_mcp_server_basic(
        self,
        mock_fastmcp,
        mock_filter,
        mock_get_spec,
    ):
        """Test basic server creation with mocked dependencies."""
        user_token = "test_token"
        base_url = "https://api.rescale.com/v3"
        mock_spec = {"paths": {"/jobs": {"get": {"operationId": "list_jobs"}}}}
        mock_filtered_spec = {"paths": {"/jobs": {"get": {"operationId": "list_jobs"}}}}
        mock_server = MagicMock()

        mock_get_spec.return_value = mock_spec
        mock_filter.return_value = mock_filtered_spec
        mock_fastmcp.from_openapi.return_value = mock_server

        result = create_api_mcp_server(user_token, base_url)

        mock_get_spec.assert_called_once_with(base_url)
        mock_filter.assert_called_once_with(mock_spec, False)
        mock_fastmcp.from_openapi.assert_called_once()

        call_args = mock_fastmcp.from_openapi.call_args
        assert call_args.kwargs["openapi_spec"] == mock_filtered_spec
        assert call_args.kwargs["name"] == "Rescale Platform API MCP Server"
        assert isinstance(call_args.kwargs["client"], httpx.AsyncClient)

        assert result == mock_server

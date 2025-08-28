"""Unit tests for tool_filters module."""

from src.rescale_api_mcp_server.tool_filters import filter_experimental_tools


class TestToolFilters:
    """Test cases for tool filtering functionality."""

    def test_filter_experimental_tools_include_all(self):
        """Test that when include_experimental=True, all tools are preserved."""
        openapi_spec = {
            "paths": {
                "/jobs": {
                    "get": {"operationId": "list_jobs", "summary": "List all jobs"},
                },
                "/experimental": {
                    "post": {
                        "operationId": "experimental_feature",
                        "summary": "EXPERIMENTAL feature",
                    },
                },
            },
        }

        result = filter_experimental_tools(openapi_spec, include_experimental=True)

        assert result == openapi_spec
        assert "/jobs" in result["paths"]
        assert "/experimental" in result["paths"]

    def test_filter_experimental_tools_exclude_experimental(self):
        """Test that tools with EXPERIMENTAL in summary are filtered out."""
        openapi_spec = {
            "paths": {
                "/jobs": {
                    "get": {"operationId": "list_jobs", "summary": "List all jobs"},
                },
                "/experimental": {
                    "post": {
                        "operationId": "experimental_feature",
                        "summary": "EXPERIMENTAL feature",
                    },
                },
            },
        }

        result = filter_experimental_tools(openapi_spec, include_experimental=False)

        assert "/jobs" in result["paths"]
        assert "/experimental" not in result["paths"]

    def test_filter_experimental_tools_preserves_original(self):
        """Test that original spec is not modified."""
        original_spec = {
            "paths": {
                "/test": {
                    "post": {"operationId": "test_op", "summary": "EXPERIMENTAL test"},
                },
            },
        }

        result = filter_experimental_tools(original_spec, include_experimental=False)

        assert "/test" in original_spec["paths"]  # Original unchanged
        assert "/test" not in result["paths"]  # Result filtered

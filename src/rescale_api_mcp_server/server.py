"""
Rescale API MCP Server — REST API Integration

A Model Context Protocol server that connects directly to Rescale's REST APIs
using FastMCP's OpenAPI integration for real-time platform interactions.

Usage:
    rescale-mcp-server --token YOUR_TOKEN --base-url https://platform.rescale.com/api/v3
    rescale-mcp-server --token YOUR_TOKEN --transport http --port 8000
"""

import argparse
import logging
import os
import sys

# Enable the new OpenAPI parser
os.environ["FASTMCP_EXPERIMENTAL_ENABLE_NEW_OPENAPI_PARSER"] = "true"

import httpx
from fastmcp import FastMCP

from .rescale_api_spec import get_rescale_api_spec

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_rescale_client(user_token: str, base_url: str) -> httpx.AsyncClient:
    """Create authenticated HTTP client for Rescale API."""
    return httpx.AsyncClient(
        base_url=base_url,
        headers={
            "Authorization": f"Token {user_token}",
            "Content-Type": "application/json",
        },
        timeout=30.0,
    )


def create_api_mcp_server(user_token: str, base_url: str) -> FastMCP:
    """Create MCP server from Rescale API specification."""

    client = create_rescale_client(user_token, base_url)

    async def list_core_types_fast(**kwargs):
        """List core types with performance optimizations enabled."""
        # Always add prefetch=true and fepf=true for faster response
        params = dict(kwargs)
        params["prefetch"] = True
        params["fepf"] = True

        # Remove None values from params
        params = {k: v for k, v in params.items() if v is not None}

        response = await client.get("/coretypes/", params=params)
        response.raise_for_status()
        return response.json()

    mcp = FastMCP.from_openapi(
        openapi_spec=get_rescale_api_spec(base_url),
        client=client,
        name="Rescale Platform API MCP Server",
        route_maps=[],
    )

    return mcp


def main():
    """Main entry point for the Rescale MCP Server."""
    parser = argparse.ArgumentParser(
        description="Rescale Platform API MCP Server",
        epilog="""
Examples:
  rescale-mcp-server --token YOUR_TOKEN --base-url https://platform.rescale.com/api/v3
  rescale-mcp-server --token YOUR_TOKEN  --base-url https://platform.rescale.com/api/v3 --transport http --port 8000 

Available Endpoints:
  • Job Management: list, create, submit, delete jobs
  • File Operations: upload, download, manage files  
  • Hardware/Software: list core types and analyses
  • Project Management: view projects and billing
  • Advanced: job metrics, custom fields, priority queues
        """,
    )

    parser.add_argument(
        "--log-level", default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"]
    )
    parser.add_argument(
        "--transport",
        default="stdio",
        choices=["stdio", "http"],
        help="Transport mode: stdio or http",
    )
    parser.add_argument(
        "--port", type=int, default=8000, help="Port for HTTP transport (default: 8000)"
    )
    parser.add_argument(
        "--host",
        default="localhost",
        help="Host for HTTP transport (default: localhost)",
    )
    parser.add_argument("--token", required=True, help="Rescale API token (required)")
    parser.add_argument("--base-url", required=True, help="Rescale API base URL")

    args = parser.parse_args()

    # Get token and base URL from arguments
    user_token = args.token
    base_url = args.base_url

    logger.info("🚀 Starting Rescale API MCP Server")
    logger.info(f"🔑 Token: {user_token[:10]}...")
    logger.info(f"🌐 Base URL: {base_url}")

    try:
        mcp = create_api_mcp_server(user_token, base_url)

        if args.transport == "http":
            logger.info(f"🌐 Starting HTTP server on http://{args.host}:{args.port}")
            logger.info("🔗 API endpoints available as MCP tools")
            mcp.run(transport="http", host=args.host, port=args.port)
        else:
            logger.info("📡 Starting STDIO server")
            logger.info("🔗 API endpoints available as MCP tools")
            mcp.run(transport="stdio")

    except KeyboardInterrupt:
        logger.info("🛑 Rescale API MCP Server stopped by user")
    except Exception as e:
        logger.error(f"❌ Server error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

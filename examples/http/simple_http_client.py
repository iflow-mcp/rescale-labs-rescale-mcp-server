"""
Simple FastMCP Python client example for MCP server.
This example uses the official FastMCP Python client for robust session and protocol handling.
See: https://gofastmcp.com/clients/client
"""

import argparse
import asyncio
import json
import sys

from fastmcp import Client as MCPClient


async def main():
    parser = argparse.ArgumentParser(
        description="Simple FastMCP client for MCP server.",
    )
    parser.add_argument(
        "--host",
        default="http://localhost:8000/mcp",
        help="MCP server host URL",
    )
    parser.add_argument("--method", default="list_jobs", help="MCP method to call")
    parser.add_argument(
        "--params",
        default=None,
        help="JSON string of params for the method",
    )
    args = parser.parse_args()

    params = json.loads(args.params) if args.params else {}

    async with MCPClient(args.host) as client:
        try:
            # List available tools first
            tools_result = await client.list_tools()
            tools = (
                tools_result.tools if hasattr(tools_result, "tools") else tools_result
            )

            print("Available tools:")
            for tool in tools:
                print(f"  - {tool.name}: {tool.description}")

            # Call the specified method/tool
            tool_names = [tool.name for tool in tools]
            if args.method in tool_names:
                # For list_jobs, limit to 2 jobs by default unless params specify otherwise
                if args.method == "list_jobs" and not params.get("page_size"):
                    params["page_size"] = 2

                print(f"\nCalling tool '{args.method}'...")
                result = await client.call_tool(args.method, params)
                print(f"Result: {result}")
            else:
                print(
                    f"\nTool '{args.method}' not found. Available tools: {tool_names}",
                )
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)


if __name__ == "__main__":
    asyncio.run(main())

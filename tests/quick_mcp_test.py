"""
Simple MCP client to test the Rescale API MCP Server.
Lists all available tools and can call specific tools.
"""

import asyncio
import logging
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def main():
    """Main function to test MCP server connection and list tools."""
    print("🚀 Rescale MCP Client Test")
    print("=" * 50)

    # Get token and base URL from user input or command line args
    if len(sys.argv) >= 3:
        token = sys.argv[1]
        base_url = sys.argv[2]
        print(f"✅ Using command line arguments")
    else:
        # Ask user for input
        token = input("🔑 Enter your Rescale API token: ").strip()
        if not token:
            print("❌ Token is required!")
            sys.exit(1)

        print("\n🌐 Select API environment:")
        print("1. Production (https://platform.rescale.com/api/v3)")
        print("2. Staging (https://platform-stage.rescale.com/api/v3)")
        print("3. Local development (http://platform-local.rescale.com:8630/api/v3)")
        print("4. Custom URL")

        choice = input("\nEnter choice (1-3, default=1): ").strip() or "1"

        if choice == "1":
            base_url = "https://platform.rescale.com/api/v3"
        elif choice == "2":
            base_url = "https://platform-stage.rescale.com/api/v3"
        elif choice == "3":
            base_url = "http://platform-local.rescale.com:8630/api/v3"
        elif choice == "4":
            base_url = input("Enter custom base URL: ").strip()
            if not base_url:
                print("❌ Base URL is required!")
                sys.exit(1)
        else:
            print("❌ Invalid choice!")
            sys.exit(1)

    print(f"🔑 Token: {token[:10]}...")
    print(f"🌐 Base URL: {base_url}")

    server_params = StdioServerParameters(
        command="python",
        args=[
            "-m",
            "src.rescale_api_mcp_server.server",
            "--token",
            token,
            "--base-url",
            base_url,
            "--transport",
            "stdio",
        ],
    )

    logger.info("🔌 Connecting to Rescale MCP Server...")

    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:

                # Initialize the session
                await session.initialize()
                logger.info("✅ Connected to MCP server!")

                # List all available tools
                logger.info("📋 Listing all available tools...")
                tools_result = await session.list_tools()

                print(f"\n🔧 Found {len(tools_result.tools)} tools:")
                print("=" * 80)

                # Group tools by category for better display
                job_tools = []
                file_tools = []
                core_tools = []
                analysis_tools = []
                other_tools = []

                for tool in tools_result.tools:
                    name_lower = tool.name.lower()
                    if "job" in name_lower:
                        job_tools.append(tool)
                    elif "file" in name_lower:
                        file_tools.append(tool)
                    elif "core" in name_lower:
                        core_tools.append(tool)
                    elif "analys" in name_lower:
                        analysis_tools.append(tool)
                    else:
                        other_tools.append(tool)

                # Display Job Management Tools
                if job_tools:
                    print("\n📋 JOB MANAGEMENT TOOLS:")
                    for tool in job_tools:
                        print(f"  • {tool.name}: {tool.description}")

                # Display File Operations Tools
                if file_tools:
                    print("\n📁 FILE OPERATIONS TOOLS:")
                    for tool in file_tools:
                        print(f"  • {tool.name}: {tool.description}")

                # Display Core Type Tools
                if core_tools:
                    print("\n🖥️  HARDWARE TOOLS:")
                    for tool in core_tools:
                        print(f"  • {tool.name}: {tool.description}")

                # Display Analysis Tools
                if analysis_tools:
                    print("\n🔬 SOFTWARE ANALYSIS TOOLS:")
                    for tool in analysis_tools:
                        print(f"  • {tool.name}: {tool.description}")

                # Display Other Tools
                if other_tools:
                    print("\n🔧 OTHER TOOLS:")
                    for tool in other_tools:
                        print(f"  • {tool.name}: {tool.description}")

                print("\n" + "=" * 80)

                # Test calling different tools to see which work
                tools_to_test = [
                    "list_core_types",
                    "list_analyses",
                    "list_jobs",
                    "list_files",
                ]

                for tool_name in tools_to_test:
                    logger.info(f"🧪 Testing {tool_name} tool...")
                    try:
                        # Use smaller page size for list_files to avoid timeout
                        params = {"page_size": 5} if tool_name == "list_files" else {}
                        result = await session.call_tool(tool_name, params)
                        print(f"\n✅ {tool_name} tool executed successfully!")
                        if hasattr(result, "content") and result.content:
                            content = (
                                result.content[0].text
                                if hasattr(result.content[0], "text")
                                else str(result.content[0])
                            )
                            print(f"📊 Response preview: {content[:200]}...")
                        else:
                            print(f"📊 Response: {result}")
                    except Exception as e:
                        print(f"\n❌ Error calling {tool_name}: {e}")
                        if "timeout" in str(e).lower():
                            print(
                                f"   ⏰ Timeout - {tool_name} endpoint taking too long",
                            )
                        elif "503" in str(e):
                            print(
                                f"   🔍 503 Service Unavailable - {tool_name} endpoint is down",
                            )
                        elif "404" in str(e):
                            print(
                                f"   🔍 404 Not Found - {tool_name} endpoint doesn't exist",
                            )
                        elif "connection" in str(e).lower():
                            print(f"   🔍 Connection issue - network problem")
                        else:
                            print(f"   ⚠️ Other error: {type(e).__name__}")

                print("\n" + "=" * 80)

                # List resources if any
                logger.info("📚 Checking for resources...")
                try:
                    resources_result = await session.list_resources()
                    if resources_result.resources:
                        print(
                            f"\n📚 Found {len(resources_result.resources)} resources:",
                        )
                        for resource in resources_result.resources:
                            print(f"  • {resource.uri}: {resource.name}")
                    else:
                        print("\n📚 No resources found (all endpoints are tools)")
                except Exception as e:
                    print(f"\n❌ Error listing resources: {e}")

    except Exception as e:
        logger.error(f"❌ Failed to connect to MCP server: {e}")
        print("\n🔍 Troubleshooting:")
        print("1. Make sure the MCP server is running")
        print("2. Check your credentials:")
        print(f"   Token: {token[:10]}... (length: {len(token)})")
        print(f"   Base URL: {base_url}")
        print("3. Verify the server path in this script")
        print("4. Try running the server manually:")
        print(
            f"   python src/rescale_api_mcp_server/server.py --token {token[:10]}... --base-url {base_url}",
        )


if __name__ == "__main__":
    print("Usage: python mcp_client_test.py [token] [base_url]")
    print("Or run without arguments to be prompted for input")
    print()
    asyncio.run(main())

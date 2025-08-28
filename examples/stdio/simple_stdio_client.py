"""
Simple stdio MCP client example.
"""

import json
import os
import subprocess
import sys


def main():
    token = os.getenv("RESCALE_API_TOKEN")
    if not token:
        print("Error: Set RESCALE_API_TOKEN environment variable", file=sys.stderr)
        sys.exit(1)

    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "src.rescale_api_mcp_server.server",
            "--token",
            token,
            "--base-url",
            "https://platform.rescale.com/api/v3",
            "--transport",
            "stdio",
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
    )

    try:
        # Check if stdin and stdout are available
        if proc.stdin is None or proc.stdout is None:
            raise RuntimeError(
                "Failed to establish stdin/stdout communication with server",
            )

        # Initialize
        proc.stdin.write(
            '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "stdio-client", "version": "1.0"}}}\n',
        )
        proc.stdin.flush()
        proc.stdout.readline()

        # Initialized notification
        proc.stdin.write('{"jsonrpc": "2.0", "method": "notifications/initialized"}\n')
        proc.stdin.flush()

        # Call list_jobs
        proc.stdin.write(
            '{"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "list_jobs", "arguments": {"page_size": 2}}}\n',
        )
        proc.stdin.flush()

        # Print response
        response = json.loads(proc.stdout.readline())
        if "result" in response and "content" in response["result"]:
            jobs = response["result"]["content"]
            print(f"Found {len(jobs)} jobs:")
            for i, job in enumerate(jobs[:2], 1):
                print(f"\nJob {i}:")
                print(json.dumps(job, indent=2))
        else:
            print("No jobs found")

    finally:
        proc.terminate()


if __name__ == "__main__":
    main()

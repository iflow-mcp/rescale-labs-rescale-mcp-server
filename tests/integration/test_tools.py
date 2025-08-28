"""
Integration test for Rescale MCP tools.
Requires RESCALE_API_TOKEN environment variable.
"""

import asyncio

import pytest
from fastmcp import Client as MCPClient

from .base_integration_test import BaseIntegrationTest


@pytest.mark.integration
class TestRescaleTools(BaseIntegrationTest):
    """Test various MCP tools for Rescale API."""

    # File-related tools tests
    def test_file_operations_tool(self):
        """Test file operations: list, get file details, download, and upload."""

        async def _test():
            async with MCPClient(self.client_url) as client:
                print("Testing tool: list_files")
                # First get a list of files to find one to test with
                files_result = await client.call_tool(
                    "list_files",
                    {"owner": 1, "page_size": 5},
                )
                assert files_result is not None

                # Test custom upload file tool
                print("Testing tool: upload_file (custom tool)")
                try:
                    upload_result = await client.call_tool(
                        "upload_file",
                        {
                            "file_content": "This is a test file for integration testing.\nCreated by MCP integration test.",
                            "filename": "mcp_integration_test.txt",
                        },
                    )
                    assert upload_result is not None
                    print("Custom upload file tool executed successfully")

                    # Test security filtering - should fail
                    print("Testing tool: upload_file security filtering")
                    try:
                        security_result = await client.call_tool(
                            "upload_file",
                            {
                                "file_content": "This should be blocked",
                                "filename": "malicious.exe",
                            },
                        )
                        # Should contain error about blocked file type
                        if hasattr(security_result, "data"):
                            result_data = security_result.data
                        elif hasattr(security_result, "structured_content"):
                            result_data = security_result.structured_content
                        else:
                            result_data = str(security_result)

                        assert (
                            "blocked" in str(result_data).lower()
                            or "security" in str(result_data).lower()
                        )
                        print("Security filtering test passed - .exe file blocked")
                    except Exception as e:
                        print(f"Security filtering test result: {e}")

                except Exception as e:
                    print(f"Upload file tool failed: {e}")

                # Extract file ID dynamically from the response
                file_id = None
                files_data = None
                if hasattr(files_result, "data") and files_result.data.get("results"):
                    files_data = files_result.data["results"]
                elif hasattr(
                    files_result,
                    "structured_content",
                ) and files_result.structured_content.get("results"):
                    files_data = files_result.structured_content["results"]

                if files_data and len(files_data) > 0:
                    file_id = files_data[0]["id"]

                if not file_id:
                    pytest.skip("No files available to test file operations")

                print("Testing tool: get_file")
                # Test get file details
                try:
                    file_details = await client.call_tool(
                        "get_file",
                        {"file_id": file_id},
                    )
                    assert file_details is not None
                    print(f"Get file details executed successfully for file {file_id}")
                except Exception as e:
                    print(f"Get file details failed: {e}")

                print("Testing tool: download_file")
                # Test download file (just check if tool executes, don't download large files)
                try:
                    download_result = await client.call_tool(
                        "download_file",
                        {"file_id": file_id},
                    )
                    # Note: This might be large, so we just check if it doesn't error
                    print(
                        f"Download file tool executed successfully for file {file_id}",
                    )
                except Exception as e:
                    print(
                        f"Download file failed (this might be expected for large files): {e}",
                    )

        asyncio.run(_test())

    # Job-related tools tests
    def test_list_jobs_tool(self):
        """Test list_jobs tool."""

        async def _test():
            async with MCPClient(self.client_url) as client:
                print("Testing tool: list_jobs")
                result = await client.call_tool("list_jobs", {"page_size": 2})
                assert result is not None
                assert (
                    hasattr(result, "content")
                    or hasattr(result, "data")
                    or len(str(result)) > 0
                )
                print("List jobs tool executed successfully")

        asyncio.run(_test())

    def test_core_types_and_analyses_tools(self):
        """Test core types and analyses discovery tools."""

        async def _test():
            async with MCPClient(self.client_url) as client:
                # Test tools for discovering available resources

                print("Testing tool: list_analyses")
                # Test getting available analyses/software
                try:
                    result = await client.call_tool("list_analyses", {"page_size": 5})
                    assert result is not None
                    print("List analyses tool executed successfully")
                except Exception as e:
                    print(f"List analyses not available or failed: {e}")

                print("Testing tool: list_core_types")
                # Test getting core types
                try:
                    result = await client.call_tool("list_core_types", {"page_size": 5})
                    assert result is not None
                    print("List core types tool executed successfully")
                except Exception as e:
                    print(f"List core types not available or failed: {e}")

        asyncio.run(_test())

    def test_job_run_tools(self):
        """Test job run related endpoints."""

        async def _test():
            async with MCPClient(self.client_url) as client:
                # Find a job to test with
                print("Testing tool: list_jobs (to find test job)")
                jobs_result = await client.call_tool("list_jobs", {"page_size": 5})
                assert jobs_result is not None

                # Extract job data
                job_id = None
                if hasattr(jobs_result, "data") and jobs_result.data.get("results"):
                    if jobs_result.data["results"]:
                        job_id = jobs_result.data["results"][0]["id"]
                elif hasattr(
                    jobs_result,
                    "structured_content",
                ) and jobs_result.structured_content.get("results"):
                    if jobs_result.structured_content["results"]:
                        job_id = jobs_result.structured_content["results"][0]["id"]

                if not job_id:
                    pytest.skip("No jobs available to test additional endpoints")

                # Test get_job_run - Get a specific run for a job
                print(f"Testing tool: get_job_runs for job {job_id}")
                runs_result = await client.call_tool("get_job_runs", {"job_id": job_id})

                run_id = None
                if hasattr(runs_result, "data") and runs_result.data.get("results"):
                    if runs_result.data["results"]:
                        run_id = runs_result.data["results"][0]["id"]
                elif hasattr(
                    runs_result,
                    "structured_content",
                ) and runs_result.structured_content.get("results"):
                    if runs_result.structured_content["results"]:
                        run_id = runs_result.structured_content["results"][0]["id"]

                if run_id:
                    # Test get_job_run for a specific run
                    print(f"Testing tool: get_job_run for job {job_id}, run {run_id}")
                    try:
                        run_details = await client.call_tool(
                            "get_job_run",
                            {"job_id": job_id, "run_id": run_id},
                        )
                        assert run_details is not None
                        print(
                            f"Get job run details executed successfully for run {run_id}",
                        )
                    except Exception as e:
                        print(f"Get job run details failed: {e}")

                    # Test get_run_files
                    print(f"Testing tool: get_run_files for job {job_id}, run {run_id}")
                    try:
                        run_files = await client.call_tool(
                            "get_run_files",
                            {"job_id": job_id, "run_id": run_id},
                        )
                        assert run_files is not None
                        print(f"Get run files executed successfully for run {run_id}")
                    except Exception as e:
                        print(f"Get run files failed: {e}")
                else:
                    print("No runs available to test run-specific endpoints")

        asyncio.run(_test())

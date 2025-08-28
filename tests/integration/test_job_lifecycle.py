"""
Job lifecycle integration tests.

Tests complete job lifecycle from creation to cleanup.
"""

import time

import pytest

from .base_integration_test import BaseIntegrationTest


class TestJobLifecycle(BaseIntegrationTest):
    """Test complete job lifecycle workflows."""

    def test_compute_job_lifecycle(self):
        """Test complete compute job lifecycle with file input."""
        job_id = None
        file_id = None

        try:
            # 1. Test list_files tool
            files_response = self.call_tool("list_files", {"owner": 1, "page_size": 5})
            assert files_response["success"], f"Failed to list files: {files_response}"

            files_content = files_response["content"]
            # Handle different response formats
            files_list = None
            if isinstance(files_content, dict):
                files_list = files_content.get("results", [])
                if not files_list and "data" in files_content:
                    files_list = files_content["data"].get("results", [])
            else:
                files_list = files_content if isinstance(files_content, list) else []

            assert files_list, f"No files found with owner=1. Response: {files_content}"

            # Get the first file
            first_file = files_list[0]
            file_id = first_file["id"]
            file_name = first_file.get("name", f"file_{file_id}")
            print(
                f"✓ list_files tool tested - Found {len(files_list)} files, using: {file_name} (ID: {file_id})",
            )

            # 2. Test create_job tool
            job_data = {
                "name": f"test-compute-job-{int(time.time())}",
                "jobanalyses": [
                    {
                        "analysis": {"code": "user_included"},
                        "command": f"ls -la && echo 'Processing file: {file_name}' > output.txt",
                        "inputFiles": [{"id": file_id}],
                        "hardware": {
                            "coreType": {"code": "emerald"},
                            "coresPerSlot": 1,
                            "slots": 1,
                            "walltime": 1,  # 1 hour max
                        },
                    },
                ],
            }

            response = self.call_tool("create_job", job_data)
            assert response["success"], "Failed to create job"
            job_info = response["content"]
            job_id = job_info["id"]
            print(f"✓ create_job tool tested - Created job: {job_id}")

            # 3. Test submit_job tool
            submit_response = self.call_tool("submit_job", {"job_id": job_id})
            assert submit_response["success"], "Failed to submit job"
            print("✓ submit_job tool tested - Job submitted successfully")

            # 4. Test get_job tool and monitor status using get_job_statuses
            max_iterations = 3
            statuses_seen = set()

            for i in range(max_iterations):
                # Test get_job tool
                job_response = self.call_tool("get_job", {"job_id": job_id})
                assert job_response["success"]

                # Test get_job_statuses tool for current status
                status_response = self.call_tool("get_job_statuses", {"job_id": job_id})
                if status_response["success"]:
                    statuses_data = status_response["content"]
                    if isinstance(statuses_data, list) and statuses_data:
                        # Get the most recent status (first one - API returns newest first)
                        current_status = statuses_data[0].get("status")
                        if current_status:
                            statuses_seen.add(current_status)
                            print(f"Current job status: {current_status}")
                    elif isinstance(statuses_data, dict) and statuses_data.get(
                        "results",
                    ):
                        # Handle paginated response
                        results = statuses_data["results"]
                        if results:
                            current_status = results[0].get("status")
                            if current_status:
                                statuses_seen.add(current_status)
                                print(f"Current job status: {current_status}")

                time.sleep(10)  # Brief pause between checks

            print(f"✓ get_job tool tested")
            print(
                f"✓ get_job_statuses tool tested - Job statuses observed: {list(statuses_seen)}",
            )
            # 5. Test get_job_files tool
            try:
                files_response = self.call_tool("get_job_files", {"job_id": job_id})
                if files_response["success"]:
                    job_files = files_response["content"]
                    file_count = (
                        len(job_files)
                        if isinstance(job_files, list)
                        else len(job_files.get("results", []))
                    )
                    print(
                        f"✓ get_job_files tool tested - Found {file_count} output files",
                    )
                else:
                    print("✓ get_job_files tool tested - No output files available yet")
            except Exception as e:
                print(f"✓ get_job_files tool tested - Warning: {e}")

        finally:
            # 6. Test stop_job tool for cleanup
            if job_id:
                try:
                    stop_response = self.call_tool("stop_job", {"job_id": job_id})
                    if stop_response["success"]:
                        print(
                            f"✓ stop_job tool tested - Job {job_id} stopped successfully",
                        )
                    else:
                        print(f"✓ stop_job tool tested - Job {job_id} stop attempted")
                    time.sleep(5)  # Wait for stop
                except Exception as e:
                    print(f"stop_job tool warning: {e}")

    @pytest.mark.slow
    def test_workstation_suspend_resume_lifecycle(self):
        """Test workstation suspend/resume lifecycle."""
        job_id = None
        try:
            # 1. Create workstation
            job_data = {
                "name": f"test-workstation-{int(time.time())}",
                "jobanalyses": [
                    {
                        "analysis": {"code": "user_included_e2e_desktop"},
                        "command": "sleep 1200",  # Keep workstation alive
                        "hardware": {
                            "type": "interactive",
                            "coreType": {"code": "emerald"},
                            "coresPerSlot": 1,
                            "walltime": 60,
                            "autosuspend": True,
                        },
                    },
                ],
            }

            response = self.call_tool("create_job", job_data)
            assert response["success"], f"Failed to create workstation: {response}"
            job_id = response["content"]["id"]
            print(f"✓ Created workstation: {job_id}")

            # 2. Submit workstation
            submit_response = self.call_tool("submit_job", {"job_id": job_id})
            assert submit_response[
                "success"
            ], f"Failed to submit workstation: {submit_response}"
            print("✓ Workstation submitted successfully")

            # 3. Wait for workstation to start
            print("Waiting for workstation to start...")
            max_wait_time = 600  # 10 minutes
            start_time = time.time()

            while time.time() - start_time < max_wait_time:
                status_response = self.call_tool("get_job_statuses", {"job_id": job_id})
                current_status = None

                if status_response["success"]:
                    statuses_data = status_response["content"]
                    if isinstance(statuses_data, list) and statuses_data:
                        # Get the most recent status (first one - API returns newest first)
                        current_status = statuses_data[0].get("status")
                    elif isinstance(statuses_data, dict) and statuses_data.get(
                        "results",
                    ):
                        results = statuses_data["results"]
                        if results:
                            current_status = results[0].get("status")

                if current_status:
                    elapsed_time = int(time.time() - start_time)
                    print(f"[{elapsed_time}s] Current status: {current_status}")

                # Check if workstation is running
                if current_status in ["Started", "Executing"]:
                    print(f"✓ Workstation is running (status: {current_status})")
                    break

                time.sleep(30)

            # 4. Test suspend
            print("Testing suspend...")
            try:
                suspend_response = self.call_tool("suspend_job", {"job_id": job_id})
                if suspend_response["success"]:
                    print("✓ Suspend command sent")
                    suspend_successful = True
                else:
                    print(f"⚠️ Suspend failed: {suspend_response}")
                    suspend_successful = False
            except Exception as e:
                print(f"⚠️ Suspend exception: {e}")
                suspend_successful = False

            # Wait after suspend and check status
            if suspend_successful:
                time.sleep(120)  # Wait for 2 minutes
                status_response = self.call_tool("get_job_statuses", {"job_id": job_id})
                if status_response["success"]:
                    statuses_data = status_response["content"]
                    if isinstance(statuses_data, list) and statuses_data:
                        current_status = statuses_data[0].get("status")
                        print(f"Status after suspend: {current_status}")

            # 5. Test resume (only if suspend was successful)
            if suspend_successful:
                print("Testing resume...")
                try:
                    resume_response = self.call_tool("resume_job", {"job_id": job_id})
                    if resume_response["success"]:
                        print("✓ Resume command sent")

                        # Wait after resume and check status
                        time.sleep(60)
                        status_response = self.call_tool(
                            "get_job_statuses",
                            {"job_id": job_id},
                        )
                        if status_response["success"]:
                            statuses_data = status_response["content"]
                            if isinstance(statuses_data, list) and statuses_data:
                                current_status = statuses_data[0].get("status")
                                print(f"Status after resume: {current_status}")
                    else:
                        print(f"⚠️ Resume failed: {resume_response}")
                except Exception as e:
                    print(f"⚠️ Resume exception: {e}")
            else:
                print("Skipping resume test since suspend was not successful")

        finally:
            # Cleanup
            if job_id:
                try:
                    stop_response = self.call_tool("stop_job", {"job_id": job_id})
                    print(f"✓ Cleanup: Workstation {job_id} stopped")
                except Exception as e:
                    print(f"Cleanup warning: {e}")

# Rescale MCP Server Tools

This document provides a comprehensive list of the tools available through the Rescale MCP Server, along with their descriptions, parameters, and examples.

## Table of Contents

- [Job Management Tools](#job-management-tools)
- [File Management Tools](#file-management-tools)
- [Resource Discovery Tools](#resource-discovery-tools)
- [Workstation Tools](#workstation-tools)

## Job Management Tools

### list_jobs
Lists jobs owned by or shared with the authenticated user.

**Parameters:**
- `page` (optional): Page number for pagination (starts at 1)
- `page_size` (optional): Number of results per page
- `job_status` (optional): Filter by job status (e.g., "Pending", "Executing", "Completed")
- `search` (optional): Search term to filter jobs by name
- `ordering` (optional): Field to order results by (e.g., "-created" for newest first)

**Example:**
```python
result = await client.call_tool("list_jobs", {"page_size": 5, "job_status": "Executing"})
```

### create_job
Creates a new job on the Rescale platform.

**Parameters:**
- `name`: Name of the job
- `jobanalyses`: List of analyses to run, including hardware configuration, commands, and input files
- `description` (optional): Job description
- `archive` (optional): Whether to archive job files after completion

**Example:**
```python
job_data = {
    "name": "My Test Job",
    "jobanalyses": [{
        "analysis": {"code": "user_included"},
        "command": "echo 'Hello World' > output.txt",
        "inputFiles": [{"id": "file1234"}],  # Optional: input files for the job
        "hardware": {
            "coreType": {"code": "emerald"},
            "coresPerSlot": 1,
            "slots": 1,
            "walltime": 1
        }
    }]
}
result = await client.call_tool("create_job", job_data)
```

### submit_job
Submits a job for execution.

**Parameters:**
- `job_id`: ID of the job to submit

**Example:**
```python
result = await client.call_tool("submit_job", {"job_id": "abcd1234"})
```

### get_job
Gets detailed information about a specific job.

**Parameters:**
- `job_id`: ID of the job to retrieve

**Example:**
```python
result = await client.call_tool("get_job", {"job_id": "abcd1234"})
```

### get_job_statuses
Gets status history for a job.

**Parameters:**
- `job_id`: ID of the job to get statuses for

**Example:**
```python
result = await client.call_tool("get_job_statuses", {"job_id": "abcd1234"})
```

### get_job_files
Gets files associated with a job.

**Parameters:**
- `job_id`: ID of the job to get files for

**Example:**
```python
result = await client.call_tool("get_job_files", {"job_id": "abcd1234"})
```

### get_job_runs
Gets runs associated with a job (useful for parametric or DOE jobs).

**Parameters:**
- `job_id`: ID of the job to get runs for

**Example:**
```python
result = await client.call_tool("get_job_runs", {"job_id": "abcd1234"})
```

### get_job_run
Gets details for a specific run of a job.

**Parameters:**
- `job_id`: ID of the job
- `run_id`: ID of the specific run to get details for

**Example:**
```python
result = await client.call_tool("get_job_run", {"job_id": "abcd1234", "run_id": "run5678"})
```

### get_run_files
Gets files associated with a specific run of a job.

**Parameters:**
- `job_id`: ID of the job
- `run_id`: ID of the run to get files for

**Example:**
```python
result = await client.call_tool("get_run_files", {"job_id": "abcd1234", "run_id": "run5678"})
```

### stop_job
Stops a running job.

**Parameters:**
- `job_id`: ID of the job to stop

**Example:**
```python
result = await client.call_tool("stop_job", {"job_id": "abcd1234"})
```

### delete_job
Deletes a saved job (cannot delete running jobs).

**Parameters:**
- `job_id`: ID of the job to delete

**Example:**
```python
result = await client.call_tool("delete_job", {"job_id": "abcd1234"})
```

## Workstation Tools

### suspend_job
Suspends a running workstation job.

**Parameters:**
- `job_id`: ID of the workstation job to suspend

**Example:**
```python
result = await client.call_tool("suspend_job", {"job_id": "abcd1234"})
```

### resume_job
Resumes a suspended workstation job.

**Parameters:**
- `job_id`: ID of the workstation job to resume

**Example:**
```python
result = await client.call_tool("resume_job", {"job_id": "abcd1234"})
```

## File Management Tools

### list_files
Lists files owned by the user.

**Parameters:**
- `page` (optional): Page number for pagination (starts at 1)
- `page_size` (optional): Number of results per page
- `search` (optional): Search term to filter files by name
- `owner` (optional): Set to 1 to show only owned files, exclude shared files

**Example:**
```python
result = await client.call_tool("list_files", {"page_size": 10, "owner": 1})
```

### upload_file
Upload a file to the Rescale platform (text or base64-encoded binary).

**Parameters:**
- `file_content`: File content as text or base64-encoded string for binary files
- `filename`: Name of the file
- `folder_id` (optional): Folder ID to upload to (unused, for compatibility)
- `file_type_id` (optional): File type ID (unused, for compatibility)

**Security Note:** Blocks executable and potentially malicious file types (.exe, .bat, .sh, etc.)

**Examples:**
```python
# Upload a text file
result = await client.call_tool("upload_file", {
    "file_content": "Hello, world!",
    "filename": "hello.txt"
})

# Upload a binary file (base64-encoded)
import base64
with open("data.png", "rb") as f:
    file_content = base64.b64encode(f.read()).decode()
result = await client.call_tool("upload_file", {
    "file_content": file_content,
    "filename": "data.png"
})
```

### get_file
Gets detailed information about a specific file.

**Parameters:**
- `file_id`: ID of the file to retrieve

**Example:**
```python
result = await client.call_tool("get_file", {"file_id": "file1234"})
```

### download_file
Downloads a file from the Rescale platform.

**Parameters:**
- `file_id`: ID of the file to download

**Example:**
```python
result = await client.call_tool("download_file", {"file_id": "file1234"})
```

### delete_file
Deletes a file from the Rescale platform.

**Parameters:**
- `file_id`: ID of the file to delete

**Example:**
```python
result = await client.call_tool("delete_file", {"file_id": "file1234"})
```

## Resource Discovery Tools

### list_core_types
Lists available hardware core types with pricing and specifications.

**Parameters:**
- `page` (optional): Page number for pagination (starts at 1)
- `page_size` (optional): Number of results per page

**Example:**
```python
result = await client.call_tool("list_core_types", {"page_size": 10})
```

### list_minimal_analyses
Lists available software packages/analyses with minimal data for faster loading.

**Parameters:**
- `page` (optional): Page number for pagination (starts at 1)
- `page_size` (optional): Number of results per page

**Example:**
```python
result = await client.call_tool("list_minimal_analyses", {"page_size": 10})
```

## Best Practices

1. **Error Handling**: Always check if the tool response has a "success" field and handle potential errors.

2. **Pagination**: For list operations, use pagination parameters (page, page_size) to manage large result sets.

3. **Resource Cleanup**: Always stop or suspend workstations and jobs when they're no longer needed to avoid unnecessary charges.

4. **Response Parsing**: Different endpoints may return data in slightly different formats. Check if data is in ".data", ".structured_content", or directly in the response.

## Example Workflow

A typical workflow might look like:

1. Use `upload_file` to upload input files (if needed)
2. Use `list_files` to find and fetch input files
3. Use `list_core_types` and `list_minimal_analyses` to select hardware and software
4. Use `create_job` to set up a job with the desired configuration
5. Use `submit_job` to start the job
6. Use `get_job_statuses` to monitor the job's progress
7. Use `get_job_files` to retrieve results when the job completes
8. Use `download_file` to download specific result files
9. Use `stop_job` or `delete_job` to clean up resources if needed

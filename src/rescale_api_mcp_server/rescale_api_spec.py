"""
Simplified Rescale API OpenAPI Specification for MCP
"""


def get_rescale_api_spec(base_url: str = "https://platform.rescale.com/api/v3"):
    """Generate Rescale API OpenAPI specification with dynamic base URL."""
    return {
        "openapi": "3.0.0",
        "info": {
            "title": "Rescale Platform API",
            "version": "3.0",
            "description": "Rescale platform REST API for high-performance computing workload management",
        },
        "servers": [{"url": base_url, "description": "Rescale API"}],
        "security": [{"ApiKeyAuth": []}],
        "components": {
            "securitySchemes": {
                "ApiKeyAuth": {
                    "type": "apiKey",
                    "in": "header",
                    "name": "Authorization",
                    "description": "API token authentication. Use format: 'Token YOUR_API_TOKEN'",
                },
            },
            "schemas": {
                "CustomField": {
                    "type": "object",
                    "required": ["name", "valueType"],
                    "properties": {
                        "name": {"type": "string", "description": "Field name"},
                        "valueType": {
                            "type": "string",
                            "enum": [
                                "text",
                                "number",
                                "select",
                                "date",
                                "file",
                                "user",
                            ],
                            "description": "Type of value this field accepts",
                        },
                        "enumOptions": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Options for select type fields",
                        },
                        "placeholder": {
                            "type": "string",
                            "description": "Placeholder text",
                        },
                        "helpText": {
                            "type": "string",
                            "description": "Help text for the field",
                        },
                        "isMultiple": {
                            "type": "boolean",
                            "description": "Whether multiple values allowed",
                        },
                        "isRequired": {
                            "type": "boolean",
                            "description": "Whether field is required",
                        },
                        "allowOther": {
                            "type": "boolean",
                            "description": "Allow custom values for select fields",
                        },
                    },
                },
            },
        },
        "paths": {
            "/coretypes/": {
                "get": {
                    "summary": "List available core types",
                    "description": "Get all available hardware core types with pricing and specifications. Always use (prefetch=true&fepf=true) for faster response times.",
                    "operationId": "list_core_types",
                    "parameters": [
                        {"name": "page", "in": "query", "schema": {"type": "integer"}},
                        {
                            "name": "page_size",
                            "in": "query",
                            "schema": {"type": "integer"},
                        },
                        {
                            "name": "prefetch",
                            "in": "query",
                            "schema": {"type": "boolean", "default": True},
                            "description": "Enable prefetching for faster response (always true)",
                        },
                        {
                            "name": "fepf",
                            "in": "query",
                            "schema": {"type": "boolean", "default": True},
                            "description": "Enable fast endpoint processing flag (always true)",
                        },
                    ],
                    "responses": {"200": {"description": "List of core types"}},
                },
            },
            "/analyses/minimal/": {
                "get": {
                    "summary": "List minimal software analyses",
                    "description": "Get a minimal list of available software packages with reduced data for faster loading",
                    "operationId": "list_minimal_analyses",
                    "parameters": [
                        {"name": "page", "in": "query", "schema": {"type": "integer"}},
                        {
                            "name": "page_size",
                            "in": "query",
                            "schema": {"type": "integer"},
                        },
                    ],
                    "responses": {
                        "200": {"description": "Minimal list of software analyses"},
                    },
                },
            },
            "/jobs/": {
                "get": {
                    "summary": "List all jobs",
                    "description": "Get all jobs owned by or shared with the authenticated user. Supports filtering by job type including workstations.",
                    "operationId": "list_jobs",
                    "parameters": [
                        {
                            "name": "page",
                            "in": "query",
                            "schema": {"type": "integer"},
                            "description": "Page number for pagination (starts at 1)",
                        },
                        {
                            "name": "page_size",
                            "in": "query",
                            "schema": {"type": "integer"},
                            "description": "Number of results per page",
                        },
                        {
                            "name": "job_status",
                            "in": "query",
                            "schema": {
                                "type": "string",
                                "enum": [
                                    "PENDING",
                                    "QUEUED",
                                    "STARTED",
                                    "VALIDATED",
                                    "EXECUTING",
                                    "COMPLETED",
                                    "STOPPING",
                                    "WAITING_FOR_CLUSTER",
                                    "FORCE_STOP",
                                    "WAITING_FOR_QUEUE",
                                ],
                            },
                            "description": "Filter by exact job status. Must be one of: PENDING, QUEUED, STARTED, VALIDATED, EXECUTING, COMPLETED, STOPPING, WAITING_FOR_CLUSTER, FORCE_STOP, WAITING_FOR_QUEUE",
                        },
                        {
                            "name": "state",
                            "in": "query",
                            "schema": {
                                "type": "string",
                                "enum": ["completed", "not_completed"],
                            },
                            "description": "Filter by job completion state: 'completed' for finished jobs, 'not_completed' for all other statuses",
                        },
                        {
                            "name": "f",
                            "in": "query",
                            "schema": {"type": "string", "enum": ["0", "1", "2"]},
                            "description": "Job visibility filter: '0'=all jobs, '1'=owned jobs only (default), '2'=shared jobs only",
                        },
                        {
                            "name": "q",
                            "in": "query",
                            "schema": {"type": "string"},
                            "description": "Text search query with support for faceted search. Plain text searches job names and analysis names. Supports facets: '#tagname' (jobs with tag), 'owner:user@example.com' (jobs by owner), 'comment:\"text\"' (jobs with comments), 'project:myproject' (jobs in project), 'software:FooWare' (jobs using software), 'version:1.2.3' (jobs using version). Combine with 'and', 'or', 'not' operators and parentheses.",
                        },
                        {
                            "name": "type",
                            "in": "query",
                            "schema": {
                                "type": "string",
                                "enum": ["workstations", "batch", "all"],
                            },
                            "description": "Filter by job type: 'workstations' for interactive workstations, 'batch' for compute jobs, 'all' for both types",
                        },
                    ],
                    "responses": {"200": {"description": "List of jobs"}},
                },
                "post": {
                    "summary": "Create a new job",
                    "description": "Submit a new job for execution. Hardware type must be specified and can be compute (default) or interactive for workstations.",
                    "operationId": "create_job",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "required": ["name", "jobanalyses"],
                                    "properties": {
                                        "name": {
                                            "type": "string",
                                            "description": "Job name",
                                        },
                                        "jobanalyses": {
                                            "type": "array",
                                            "description": "List of software analyses to run",
                                            "items": {
                                                "type": "object",
                                                "required": ["analysis"],
                                                "properties": {
                                                    "analysis": {
                                                        "type": "object",
                                                        "required": ["code"],
                                                        "properties": {
                                                            "code": {
                                                                "type": "string",
                                                                "description": "Analysis code (e.g. for compute 'user_included', 'openfoam' and for interactive workstations 'user_included_e2e_desktop')",
                                                            },
                                                            "version": {
                                                                "type": "string",
                                                                "description": "Analysis version (optional, will use default if not specified)",
                                                            },
                                                        },
                                                    },
                                                    "command": {
                                                        "type": "string",
                                                        "description": "Command to execute",
                                                    },
                                                    "envVars": {
                                                        "type": "object",
                                                        "description": "Environment variables for the analysis",
                                                        "additionalProperties": {
                                                            "type": "string",
                                                        },
                                                    },
                                                    "useMpi": {
                                                        "type": "boolean",
                                                        "description": "Whether to use MPI",
                                                        "default": False,
                                                    },
                                                    "useRescaleLicense": {
                                                        "type": "boolean",
                                                        "description": "Whether to use Rescale-provided license",
                                                        "default": False,
                                                    },
                                                    "flags": {
                                                        "type": "object",
                                                        "description": "Analysis execution flags",
                                                        "properties": {
                                                            "igCv": {
                                                                "type": "boolean",
                                                                "description": "Ignore convergence flag",
                                                            },
                                                        },
                                                    },
                                                    "inputFiles": {
                                                        "type": "array",
                                                        "description": "Input files for the job",
                                                        "items": {
                                                            "type": "object",
                                                            "properties": {
                                                                "id": {
                                                                    "type": "string",
                                                                    "description": "File ID",
                                                                },
                                                            },
                                                        },
                                                    },
                                                    "inputFolders": {
                                                        "type": "array",
                                                        "description": "Input folders for the job",
                                                        "items": {
                                                            "type": "object",
                                                            "properties": {
                                                                "id": {
                                                                    "type": "string",
                                                                    "description": "Folder ID",
                                                                },
                                                            },
                                                        },
                                                    },
                                                    "hardware": {
                                                        "type": "object",
                                                        "description": "Hardware configuration",
                                                        "required": ["coresPerSlot"],
                                                        "properties": {
                                                            "coreType": {
                                                                "type": "object",
                                                                "description": "Core type configuration. Use either this or coreClass.",
                                                                "properties": {
                                                                    "code": {
                                                                        "type": "string",
                                                                        "description": "Core type code (e.g. 'emerald', 'standard-plus')",
                                                                    },
                                                                },
                                                                "required": ["code"],
                                                            },
                                                            "coreClass": {
                                                                "type": "object",
                                                                "description": "Core type set configuration. Use either this or coreType.",
                                                                "properties": {
                                                                    "code": {
                                                                        "type": "string",
                                                                        "description": "Core type set code",
                                                                    },
                                                                },
                                                                "required": ["code"],
                                                            },
                                                            "coresPerSlot": {
                                                                "type": "integer",
                                                                "description": "Number of cores per slot",
                                                            },
                                                            "slots": {
                                                                "type": "integer",
                                                                "description": "Number of slots (defaults to 1 if not specified)",
                                                                "default": 1,
                                                            },
                                                            "walltime": {
                                                                "type": "integer",
                                                                "description": "Maximum runtime in minutes (for workstations) or hours (for compute jobs)",
                                                            },
                                                            "type": {
                                                                "type": "string",
                                                                "description": "Hardware type: 'compute' for batch jobs (default), 'interactive' for workstations, 'mountable_storage' for storage devices",
                                                                "enum": [
                                                                    "compute",
                                                                    "interactive",
                                                                    "mountable_storage",
                                                                ],
                                                                "default": "compute",
                                                            },
                                                            "autosuspend": {
                                                                "type": "boolean",
                                                                "description": "Whether to automatically suspend the job when idle",
                                                                "default": False,
                                                            },
                                                        },
                                                    },
                                                    "onDemandLicenseSeller": {
                                                        "type": "string",
                                                        "description": "On-demand license seller (optional)",
                                                    },
                                                    "envVars": {
                                                        "type": "object",
                                                        "description": "Environment variables for the job",
                                                    },
                                                    "postProcessScript": {
                                                        "type": "string",
                                                        "description": "Post-process script file ID",
                                                    },
                                                    "postProcessScriptCommand": {
                                                        "type": "string",
                                                        "description": "Post-process script command",
                                                        "default": "",
                                                    },
                                                },
                                            },
                                        },
                                        "jobvariables": {
                                            "type": "array",
                                            "description": "List of job variables for DOE (Design of Experiments) jobs",
                                            "items": {
                                                "type": "object",
                                                "required": [
                                                    "name",
                                                    "variableType",
                                                    "displayOrder",
                                                ],
                                                "properties": {
                                                    "name": {
                                                        "type": "string",
                                                        "description": "Variable name",
                                                    },
                                                    "variableType": {
                                                        "type": "string",
                                                        "enum": [
                                                            "Param",
                                                            "Design",
                                                            "Output",
                                                            "Case",
                                                            "Constraint",
                                                            "Objective",
                                                        ],
                                                        "description": "Type of variable for DOE analysis",
                                                    },
                                                    "displayOrder": {
                                                        "type": "integer",
                                                        "description": "Order in which variables appear in UI",
                                                    },
                                                    "valueGeneratorType": {
                                                        "type": "string",
                                                        "enum": [
                                                            "Normal",
                                                            "Uniform",
                                                            "Linspace",
                                                            "FixedRange",
                                                            "Triangular",
                                                            "LogNormal",
                                                        ],
                                                        "description": "Type of value generator for the variable",
                                                    },
                                                    "valueGeneratorSettings": {
                                                        "type": "object",
                                                        "description": "JSON blob describing the generator settings",
                                                    },
                                                },
                                            },
                                        },
                                        "paramFile": {
                                            "type": "object",
                                            "description": "File with parameter variables for DOE jobs",
                                            "properties": {
                                                "id": {
                                                    "type": "string",
                                                    "description": "Parameter file ID",
                                                },
                                            },
                                        },
                                        "caseFile": {
                                            "type": "object",
                                            "description": "File with case variables for DOE jobs",
                                            "properties": {
                                                "id": {
                                                    "type": "string",
                                                    "description": "Case file ID",
                                                },
                                            },
                                        },
                                        "expectedRuns": {
                                            "type": "integer",
                                            "description": "Number of runs for a DOE job, will be 1 for basic jobs",
                                        },
                                        "includeNominalRun": {
                                            "type": "boolean",
                                            "description": "Whether to include a nominal baseline run for DOE job",
                                        },
                                        "monteCarloIterations": {
                                            "type": "integer",
                                            "description": "Number of iterations for Monte Carlo optimization job",
                                        },
                                        "archiveFilters": {
                                            "type": "array",
                                            "description": "Patterns for files to archive",
                                            "items": {
                                                "type": "object",
                                                "properties": {
                                                    "selector": {
                                                        "type": "string",
                                                        "description": "File selector pattern",
                                                    },
                                                    "caseSensitive": {
                                                        "type": "boolean",
                                                        "description": "Whether pattern matching is case sensitive",
                                                        "default": False,
                                                    },
                                                    "include": {
                                                        "type": "boolean",
                                                        "description": "Whether to include or exclude matching files",
                                                        "default": True,
                                                    },
                                                    "filterType": {
                                                        "type": "string",
                                                        "description": "Type of filter",
                                                    },
                                                },
                                                "required": ["selector"],
                                            },
                                        },
                                        "resourceFilters": {
                                            "type": "array",
                                            "description": "Filters on file resources",
                                            "items": {
                                                "type": "object",
                                                "properties": {
                                                    "selector": {
                                                        "type": "string",
                                                        "description": "Resource filter pattern",
                                                    },
                                                    "include": {
                                                        "type": "boolean",
                                                        "description": "Whether to include or exclude",
                                                        "default": True,
                                                    },
                                                    "filterType": {
                                                        "type": "string",
                                                        "description": "Type of filter",
                                                    },
                                                    "caseSensitive": {
                                                        "type": "boolean",
                                                        "description": "Whether pattern matching is case sensitive",
                                                        "default": False,
                                                    },
                                                },
                                                "required": ["selector"],
                                            },
                                        },
                                        "billingPriorityValue": {
                                            "type": "string",
                                            "enum": [
                                                "INSTANT",
                                                "ON_DEMAND",
                                                "RESERVED",
                                            ],
                                            "description": "Priority for job hardware: INSTANT=On Demand Priority, ON_DEMAND=On Demand Economy, RESERVED=On Demand Reserved",
                                        },
                                        "isLowPriority": {
                                            "type": "boolean",
                                            "description": "Whether job should run at low priority",
                                        },
                                        "isTemplateDryRun": {
                                            "type": "boolean",
                                            "description": "Whether this is a template dry run",
                                        },
                                        "projectId": {
                                            "type": "string",
                                            "description": "External project ID for job assignment",
                                        },
                                        "description": {
                                            "type": "string",
                                            "description": "Job description",
                                            "default": "",
                                        },
                                        "cidrRule": {
                                            "type": "string",
                                            "description": "CIDR rule for network access",
                                            "default": "",
                                        },
                                        "clonedFrom": {
                                            "type": "string",
                                            "description": "ID of job this was cloned from (if applicable)",
                                        },
                                        "attachedJobs": {
                                            "type": "array",
                                            "description": "Array of attached job IDs",
                                            "items": {"type": "string"},
                                        },
                                        "inputFileParseTask": {
                                            "type": "string",
                                            "description": "Input file parse task ID",
                                            "default": "",
                                        },
                                        "isTemplate": {
                                            "type": "boolean",
                                            "description": "Whether this job is a template",
                                            "default": False,
                                        },
                                        "templatedFrom": {
                                            "type": "string",
                                            "description": "ID of template this job was created from",
                                        },
                                        "customFieldValue": {
                                            "type": "string",
                                            "description": "Custom field value",
                                            "default": "",
                                        },
                                        "studyId": {
                                            "type": "string",
                                            "description": "Study ID for grouped jobs",
                                        },
                                        "jobAutomations": {
                                            "type": "array",
                                            "description": "Array of job automation configurations",
                                            "items": {"type": "object"},
                                        },
                                        "autoAttachCloudfilesystem": {
                                            "type": "string",
                                            "description": "Cloud filesystem to auto-attach",
                                        },
                                    },
                                },
                            },
                        },
                    },
                    "responses": {"201": {"description": "Job created successfully"}},
                },
            },
            "/jobs/{job_id}/": {
                "get": {
                    "summary": "Get job details",
                    "description": "Get detailed information about a specific job",
                    "operationId": "get_job",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"200": {"description": "Job details"}},
                },
                "delete": {
                    "summary": "Delete job",
                    "description": "Delete a saved job (cannot delete running jobs)",
                    "operationId": "delete_job",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"204": {"description": "Job deleted successfully"}},
                },
            },
            "/jobs/{job_id}/submit/": {
                "post": {
                    "summary": "Submit job for execution",
                    "description": "Submit a saved job to start execution",
                    "operationId": "submit_job",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"200": {"description": "Job submitted successfully"}},
                },
            },
            "/jobs/{job_id}/statuses/": {
                "get": {
                    "summary": "Get job status history",
                    "description": "Get the status history for a job",
                    "operationId": "get_job_statuses",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"200": {"description": "Job status history"}},
                },
            },
            "/jobs/{job_id}/files/": {
                "get": {
                    "summary": "List job output files",
                    "description": "Get all output files for a completed job",
                    "operationId": "get_job_files",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                        {"name": "search", "in": "query", "schema": {"type": "string"}},
                        {"name": "page", "in": "query", "schema": {"type": "integer"}},
                        {
                            "name": "page_size",
                            "in": "query",
                            "schema": {"type": "integer"},
                        },
                    ],
                    "responses": {"200": {"description": "Job output files"}},
                },
            },
            "/jobs/{job_id}/runs/": {
                "get": {
                    "summary": "List job runs",
                    "description": "Get all runs for a job (DOE jobs have multiple runs)",
                    "operationId": "get_job_runs",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"200": {"description": "Job runs"}},
                },
            },
            "/jobs/{job_id}/runs/{run_id}/": {
                "get": {
                    "summary": "Get specific run details",
                    "description": "Get details for a specific job run",
                    "operationId": "get_job_run",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                        {
                            "name": "run_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"200": {"description": "Run details"}},
                },
            },
            "/jobs/{job_id}/runs/{run_id}/files/": {
                "get": {
                    "summary": "List run output files",
                    "description": "Get output files for a specific run",
                    "operationId": "get_run_files",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                        {
                            "name": "run_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"200": {"description": "Run output files"}},
                },
            },
            "/jobs/{job_id}/stop/": {
                "post": {
                    "summary": "Stop a running job",
                    "description": "Gracefully stop a running job and save output files",
                    "operationId": "stop_job",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {
                        "202": {"description": "Stop request submitted successfully"},
                    },
                },
            },
            "/jobs/{job_id}/suspend/": {
                "post": {
                    "summary": "Suspend a running job",
                    "description": "Suspend a running job to pause execution and save current state",
                    "operationId": "suspend_job",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {
                        "202": {
                            "description": "Suspend request submitted successfully",
                        },
                    },
                },
            },
            "/jobs/{job_id}/resume/": {
                "post": {
                    "summary": "Resume a suspended job",
                    "description": "Resume a previously suspended job to continue execution",
                    "operationId": "resume_job",
                    "parameters": [
                        {
                            "name": "job_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {
                        "202": {"description": "Resume request submitted successfully"},
                    },
                },
            },
            "/files/": {
                "get": {
                    "summary": "List all files (owned only - optimized)",
                    "description": "Get all files owned by the user. For optimal performance, always set owner=1 to exclude shared files unless specifically requesting shared files.",
                    "operationId": "list_files",
                    "parameters": [
                        {
                            "name": "page",
                            "in": "query",
                            "schema": {"type": "integer"},
                            "description": "Page number for pagination (starts at 1)",
                        },
                        {
                            "name": "page_size",
                            "in": "query",
                            "schema": {"type": "integer"},
                            "description": "Number of results per page",
                        },
                        {
                            "name": "search",
                            "in": "query",
                            "schema": {"type": "string"},
                            "description": "The (partial) file name to search for",
                        },
                        {
                            "name": "owner",
                            "in": "query",
                            "schema": {"type": "integer", "default": 1},
                            "description": "Always set to 1 to exclude shared files for better performance",
                        },
                    ],
                    "responses": {"200": {"description": "List of files"}},
                },
            },
            "/files/{file_id}/": {
                "get": {
                    "summary": "Get file metadata",
                    "description": "Get metadata for a specific file",
                    "operationId": "get_file",
                    "parameters": [
                        {
                            "name": "file_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"200": {"description": "File metadata"}},
                },
                "delete": {
                    "summary": "Delete file",
                    "description": "Delete a file from storage",
                    "operationId": "delete_file",
                    "parameters": [
                        {
                            "name": "file_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {"204": {"description": "File deleted successfully"}},
                },
            },
            "/files/{file_id}/contents/": {
                "get": {
                    "summary": "Download file",
                    "description": "Download file content. Supports HTTP Range requests (RFC7233) for partial downloads. Files larger than 5GB should use Rescale CLI or Transfer Manager.",
                    "operationId": "download_file",
                    "parameters": [
                        {
                            "name": "file_id",
                            "in": "path",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                    ],
                    "responses": {
                        "200": {"description": "File content"},
                        "206": {"description": "Partial content (for Range requests)"},
                    },
                },
            },
            # "/files/{file_id}/lines/": {
            #     "get": {
            #         "summary": "Get plaintext file content as lines",
            #         "description": "Retrieve the content of a plain text file as an array of lines. Files larger than 5GB should use Rescale CLI or Transfer Manager.",
            #         "operationId": "get_file_lines",
            #         "parameters": [
            #             {
            #                 "name": "file_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {
            #             "200": {
            #                 "description": "File content as lines",
            #                 "content": {
            #                     "application/json": {
            #                         "schema": {
            #                             "type": "object",
            #                             "properties": {
            #                                 "lines": {
            #                                     "type": "array",
            #                                     "items": {"type": "string"},
            #                                     "description": "Array of strings, each representing a line in the file",
            #                                 },
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #     },
            # },
            # #🧪  EXPERIMENTAL ENDPOINTS - These tools may not work correctly
            # "/jobs/{job_id}/force_stop/": {
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Force stop a running job",
            #         "description": "Forcefully terminate job application, output files will still be saved.",
            #         "operationId": "force_stop_job",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {
            #             "202": {
            #                 "description": "Force stop request submitted successfully",
            #             },
            #         },
            #     },
            # },
            # "/jobs/{job_id}/shutdown/": {
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Immediately shutdown job",
            #         "description": "Immediately terminate job, all output data will be lost (use with caution). ",
            #         "operationId": "shutdown_job",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {
            #             "202": {
            #                 "description": "Shutdown request submitted successfully",
            #             },
            #         },
            #     },
            # },
            # "/jobs/{job_id}/share/": {
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Share a job with another user",
            #         "description": "Share job with another user in your organization. ",
            #         "operationId": "share_job",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["email"],
            #                         "properties": {
            #                             "email": {
            #                                 "type": "string",
            #                                 "description": "Email address of user to share with",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {"200": {"description": "Job shared successfully"}},
            #     },
            # },
            # "/jobs/{job_id}/cluster_statuses/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] Get job cluster status history",
            #         "description": "Get the cluster status history for a job. ",
            #         "operationId": "get_job_cluster_statuses",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job cluster status history"}},
            #     },
            # },
            # "/jobs/{job_id}/extendedlogs/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] Get job extended logs",
            #         "description": "Get comprehensive job logs including statuses and user logs. ",
            #         "operationId": "get_job_extended_logs",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job extended logs"}},
            #     },
            # },
            # "/jobs/{job_id}/instances/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] List job instances",
            #         "description": "Get VM instances for a job. ",
            #         "operationId": "list_job_instances",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job instances"}},
            #     },
            # },
            # "/jobs/{job_id}/custom-fields/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] List custom fields on a job",
            #         "description": "Get custom field definitions and values for a job. ",
            #         "operationId": "list_job_custom_fields",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job custom fields"}},
            #     },
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Submit custom field values for a job",
            #         "description": "Set custom field values on a job. ",
            #         "operationId": "submit_job_custom_fields",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "description": "Key-value pairs where keys are custom field names",
            #                         "additionalProperties": {
            #                             "oneOf": [
            #                                 {"type": "string"},
            #                                 {"type": "number"},
            #                                 {"type": "boolean"},
            #                                 {
            #                                     "type": "array",
            #                                     "items": {"type": "string"},
            #                                 },
            #                             ],
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {
            #             "200": {"description": "Custom fields updated successfully"},
            #         },
            #     },
            # },
            # "/jobs/{job_id}/custom-fields/assigned/": {
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Assign custom fields to a job",
            #         "description": "Create custom fields specific to a job. ",
            #         "operationId": "assign_job_custom_fields",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["fields"],
            #                         "properties": {
            #                             "fields": {
            #                                 "type": "object",
            #                                 "description": "Categories of custom fields",
            #                                 "properties": {
            #                                     "Context": {
            #                                         "type": "array",
            #                                         "items": {
            #                                             "$ref": "#/components/schemas/CustomField",
            #                                         },
            #                                     },
            #                                     "Inputs": {
            #                                         "type": "array",
            #                                         "items": {
            #                                             "$ref": "#/components/schemas/CustomField",
            #                                         },
            #                                     },
            #                                     "Findings": {
            #                                         "type": "array",
            #                                         "items": {
            #                                             "$ref": "#/components/schemas/CustomField",
            #                                         },
            #                                     },
            #                                 },
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {
            #             "200": {"description": "Custom fields assigned successfully"},
            #         },
            #     },
            # },
            # "/jobs/{job_id}/tags/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] Get job tags",
            #         "description": "List all tags on a job. ",
            #         "operationId": "list_job_tags",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job tags"}},
            #     },
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Add tag to job",
            #         "description": "Add a new tag to a job. ",
            #         "operationId": "add_job_tag",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["name"],
            #                         "properties": {
            #                             "name": {
            #                                 "type": "string",
            #                                 "description": "Tag name to add",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {"200": {"description": "Tag added successfully"}},
            #     },
            # },
            # "/jobs/{job_id}/tags/{tag_name}/": {
            #     "delete": {
            #         "summary": "🧪 [EXPERIMENTAL] Remove tag from job",
            #         "description": "Remove a specific tag from a job. ",
            #         "operationId": "remove_job_tag",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #             {
            #                 "name": "tag_name",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"204": {"description": "Tag removed successfully"}},
            #     },
            # },
            # "/jobs/{job_id}/clone/": {
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Clone a job",
            #         "description": "Create a new job as a copy of an existing job. ",
            #         "operationId": "clone_job",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "properties": {
            #                             "name": {
            #                                 "type": "string",
            #                                 "description": "Name for the cloned job",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {"201": {"description": "Job cloned successfully"}},
            #     },
            # },
            # "/jobs/{job_id}/metrics/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] Get job performance metrics",
            #         "description": "Get CPU, memory, and other performance metrics for a running job. ",
            #         "operationId": "get_job_metrics",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #             {
            #                 "name": "start",
            #                 "in": "query",
            #                 "schema": {"type": "string", "format": "date-time"},
            #             },
            #             {
            #                 "name": "end",
            #                 "in": "query",
            #                 "schema": {"type": "string", "format": "date-time"},
            #             },
            #             {
            #                 "name": "metric",
            #                 "in": "query",
            #                 "schema": {
            #                     "type": "string",
            #                     "enum": ["cpu", "memory", "network", "disk"],
            #                 },
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job performance metrics"}},
            #     },
            # },
            # "/jobs/{job_id}/cost/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] Get job cost information",
            #         "description": "Get detailed cost breakdown for a job. ",
            #         "operationId": "get_job_cost",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job cost information"}},
            #     },
            # },
            # "/jobs/{job_id}/workspace/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] Get job workspace details",
            #         "description": "Get workspace configuration and access details for a job. ",
            #         "operationId": "get_job_workspace",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Job workspace details"}},
            #     },
            # },
            # "/jobs/custom-fields/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] List workspace custom fields",
            #         "description": "Get all custom field definitions available in the workspace. ",
            #         "operationId": "list_workspace_custom_fields",
            #         "responses": {"200": {"description": "Workspace custom fields"}},
            #     },
            # },
            # "/data/jobs": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] List jobs metadata",
            #         "description": "Get comprehensive job metadata for analytics. ",
            #         "operationId": "list_jobs_metadata",
            #         "parameters": [
            #             {
            #                 "name": "limit",
            #                 "in": "query",
            #                 "schema": {
            #                     "type": "integer",
            #                     "maximum": 10000,
            #                     "default": 100,
            #                 },
            #                 "description": "Limits the number of records returned",
            #             },
            #             {
            #                 "name": "offset",
            #                 "in": "query",
            #                 "schema": {"type": "integer"},
            #             },
            #             {
            #                 "name": "fields",
            #                 "in": "query",
            #                 "schema": {"type": "string"},
            #                 "description": "Comma-separated list of fields: date_created, name, status, owner, project, hardware, job_analyses, priority, tags, custom_values, job_id, study",
            #             },
            #             {
            #                 "name": "createdAfter",
            #                 "in": "query",
            #                 "schema": {"type": "string", "format": "date"},
            #                 "description": "Filter for resources created after this date (YYYY-MM-DD)",
            #             },
            #             {
            #                 "name": "createdBefore",
            #                 "in": "query",
            #                 "schema": {"type": "string", "format": "date"},
            #                 "description": "Filter for resources created before this date (YYYY-MM-DD)",
            #             },
            #         ],
            #         "responses": {"200": {"description": "Jobs metadata"}},
            #     },
            # },
            # "/data/jobs/fields": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] List available metadata fields",
            #         "description": "Get all available fields for jobs metadata endpoint (Beta). ",
            #         "operationId": "list_jobs_metadata_fields",
            #         "responses": {"200": {"description": "Available fields"}},
            #     },
            # },
            # "/files/contents/": {
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Upload binary file",
            #         "description": "Upload a binary file to Rescale using multipart/form-data (max 5GB). For text files with MCP client compatibility, use POST /files/ instead. Files larger than 5GB should use Rescale CLI, Transfer Manager, or Enhanced Uploads.",
            #         "operationId": "upload_file",
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "multipart/form-data": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["file"],
            #                         "properties": {
            #                             "file": {
            #                                 "type": "string",
            #                                 "format": "binary",
            #                                 "description": "File content as binary data",
            #                             },
            #                             "filename": {
            #                                 "type": "string",
            #                                 "description": "Name of the file being uploaded (optional, will use original filename if not provided)",
            #                             },
            #                             "typeId": {
            #                                 "type": "integer",
            #                                 "description": "File type: 1=input, 2=template, 3=parameter, 4=script, 5=output, 7=design variable, 8=case, 9=optimizer, 10=temporary",
            #                                 "enum": [1, 2, 3, 4, 5, 7, 8, 9, 10],
            #                                 "default": 1,
            #                             },
            #                             "current_folder_id": {
            #                                 "type": "string",
            #                                 "description": "ID of the Library folder to upload the file to (optional, defaults to MyLibrary root folder)",
            #                             },
            #                         },
            #                     },
            #                     "encoding": {
            #                         "file": {"contentType": "application/octet-stream"},
            #                     },
            #                 },
            #                 "application/octet-stream": {
            #                     "schema": {
            #                         "type": "string",
            #                         "format": "binary",
            #                         "description": "Raw file content for direct binary upload",
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {
            #             "201": {
            #                 "description": "File uploaded successfully",
            #                 "content": {
            #                     "application/json": {
            #                         "schema": {
            #                             "type": "object",
            #                             "properties": {
            #                                 "typeId": {
            #                                     "type": "integer",
            #                                     "description": "File type ID",
            #                                 },
            #                                 "name": {
            #                                     "type": "string",
            #                                     "description": "File name",
            #                                 },
            #                                 "dateUploaded": {
            #                                     "type": "string",
            #                                     "format": "date-time",
            #                                     "description": "Upload timestamp",
            #                                 },
            #                                 "relativePath": {
            #                                     "type": "string",
            #                                     "description": "Relative path of the file",
            #                                 },
            #                                 "encodedEncryptionKey": {
            #                                     "type": "string",
            #                                     "description": "Encryption key for the file",
            #                                 },
            #                                 "downloadUrl": {
            #                                     "type": "string",
            #                                     "description": "URL to download the file",
            #                                 },
            #                                 "sharedWith": {
            #                                     "type": "array",
            #                                     "items": {"type": "string"},
            #                                     "description": "List of users the file is shared with",
            #                                 },
            #                                 "decryptedSize": {
            #                                     "type": "integer",
            #                                     "description": "File size in bytes",
            #                                 },
            #                                 "owner": {
            #                                     "type": "string",
            #                                     "description": "File owner email",
            #                                 },
            #                                 "path": {
            #                                     "type": "string",
            #                                     "description": "Full storage path",
            #                                 },
            #                                 "isUploaded": {
            #                                     "type": "boolean",
            #                                     "description": "Whether upload is complete",
            #                                 },
            #                                 "viewInBrowser": {
            #                                     "type": "boolean",
            #                                     "description": "Whether file can be viewed in browser",
            #                                 },
            #                                 "id": {
            #                                     "type": "string",
            #                                     "description": "Unique file identifier",
            #                                 },
            #                                 "isDeleted": {
            #                                     "type": "boolean",
            #                                     "description": "Whether file is deleted",
            #                                 },
            #                                 "md5": {
            #                                     "type": "string",
            #                                     "description": "MD5 hash of file content",
            #                                 },
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #     },
            #     "put": {
            #         "summary": "🧪 [EXPERIMENTAL] Upload binary file (alternative method)",
            #         "description": "Upload a binary file to Rescale using PUT method with multipart/form-data (max 5GB). For text files with MCP client compatibility, use POST /files/ instead. Files larger than 5GB should use Rescale CLI, Transfer Manager, or Enhanced Uploads.",
            #         "operationId": "upload_file_put",
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "multipart/form-data": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["file"],
            #                         "properties": {
            #                             "file": {
            #                                 "type": "string",
            #                                 "format": "binary",
            #                                 "description": "File content as binary data",
            #                             },
            #                             "filename": {
            #                                 "type": "string",
            #                                 "description": "Name of the file being uploaded (optional, will use original filename if not provided)",
            #                             },
            #                             "typeId": {
            #                                 "type": "integer",
            #                                 "description": "File type: 1=input, 2=template, 3=parameter, 4=script, 5=output, 7=design variable, 8=case, 9=optimizer, 10=temporary",
            #                                 "enum": [1, 2, 3, 4, 5, 7, 8, 9, 10],
            #                                 "default": 1,
            #                             },
            #                             "current_folder_id": {
            #                                 "type": "string",
            #                                 "description": "ID of the Library folder to upload the file to (optional, defaults to MyLibrary root folder)",
            #                             },
            #                         },
            #                     },
            #                     "encoding": {
            #                         "file": {"contentType": "application/octet-stream"},
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {
            #             "201": {
            #                 "description": "File uploaded successfully",
            #                 "content": {
            #                     "application/json": {
            #                         "schema": {
            #                             "type": "object",
            #                             "properties": {
            #                                 "typeId": {
            #                                     "type": "integer",
            #                                     "description": "File type ID",
            #                                 },
            #                                 "name": {
            #                                     "type": "string",
            #                                     "description": "File name",
            #                                 },
            #                                 "dateUploaded": {
            #                                     "type": "string",
            #                                     "format": "date-time",
            #                                     "description": "Upload timestamp",
            #                                 },
            #                                 "relativePath": {
            #                                     "type": "string",
            #                                     "description": "Relative path of the file",
            #                                 },
            #                                 "encodedEncryptionKey": {
            #                                     "type": "string",
            #                                     "description": "Encryption key for the file",
            #                                 },
            #                                 "downloadUrl": {
            #                                     "type": "string",
            #                                     "description": "URL to download the file",
            #                                 },
            #                                 "sharedWith": {
            #                                     "type": "array",
            #                                     "items": {"type": "string"},
            #                                     "description": "List of users the file is shared with",
            #                                 },
            #                                 "decryptedSize": {
            #                                     "type": "integer",
            #                                     "description": "File size in bytes",
            #                                 },
            #                                 "owner": {
            #                                     "type": "string",
            #                                     "description": "File owner email",
            #                                 },
            #                                 "path": {
            #                                     "type": "string",
            #                                     "description": "Full storage path",
            #                                 },
            #                                 "isUploaded": {
            #                                     "type": "boolean",
            #                                     "description": "Whether upload is complete",
            #                                 },
            #                                 "viewInBrowser": {
            #                                     "type": "boolean",
            #                                     "description": "Whether file can be viewed in browser",
            #                                 },
            #                                 "id": {
            #                                     "type": "string",
            #                                     "description": "Unique file identifier",
            #                                 },
            #                                 "isDeleted": {
            #                                     "type": "boolean",
            #                                     "description": "Whether file is deleted",
            #                                 },
            #                                 "md5": {
            #                                     "type": "string",
            #                                     "description": "MD5 hash of file content",
            #                                 },
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #     },
            # },
            # "/files/{file_id}/tags/": {
            #     "get": {
            #         "summary": "🧪 [EXPERIMENTAL] Get file tags",
            #         "description": "List all tags on a file. ",
            #         "operationId": "list_file_tags",
            #         "parameters": [
            #             {
            #                 "name": "file_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {
            #             "200": {
            #                 "description": "File tags",
            #                 "content": {
            #                     "application/json": {
            #                         "schema": {
            #                             "type": "array",
            #                             "items": {
            #                                 "type": "object",
            #                                 "properties": {
            #                                     "name": {
            #                                         "type": "string",
            #                                         "description": "The displayed name of the tag",
            #                                     },
            #                                     "normalizedName": {
            #                                         "type": "string",
            #                                         "description": "The normalized name with spaces, dashes, and underscores removed",
            #                                     },
            #                                 },
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #     },
            #     "post": {
            #         "summary": "🧪 [EXPERIMENTAL] Add tag to file",
            #         "description": "Add a new or existing tag to a file. ",
            #         "operationId": "add_file_tag",
            #         "parameters": [
            #             {
            #                 "name": "file_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["name"],
            #                         "properties": {
            #                             "name": {
            #                                 "type": "string",
            #                                 "description": "Tag name to add",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {
            #             "200": {
            #                 "description": "Tag added successfully",
            #                 "content": {
            #                     "application/json": {
            #                         "schema": {
            #                             "type": "object",
            #                             "properties": {
            #                                 "name": {
            #                                     "type": "string",
            #                                     "description": "The displayed name of the tag",
            #                                 },
            #                                 "normalizedName": {
            #                                     "type": "string",
            #                                     "description": "The normalized name with spaces, dashes, and underscores removed",
            #                                 },
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #     },
            #     "delete": {
            #         "summary": "🧪 [EXPERIMENTAL] Remove tag from file",
            #         "description": "Remove a tag from a file. ",
            #         "operationId": "remove_file_tag",
            #         "parameters": [
            #             {
            #                 "name": "file_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["name"],
            #                         "properties": {
            #                             "name": {
            #                                 "type": "string",
            #                                 "description": "Tag name to remove",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {"204": {"description": "Tag removed successfully"}},
            #     },
            # },
            # "/analyses/": {
            #     "get": {
            #         "summary": "List available software analyses",
            #         "description": "Get all available software packages and their versions",
            #         "operationId": "list_analyses",
            #         "parameters": [
            #             {"name": "page", "in": "query", "schema": {"type": "integer"}},
            #             {
            #                 "name": "page_size",
            #                 "in": "query",
            #                 "schema": {"type": "integer"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "List of software analyses"}},
            #     },
            # },
            # "/jobs/{job_id}/runs/{run_id}/directory-contents/": {
            #     "get": {
            #         "summary": "List run directory contents",
            #         "description": "Get files from a run's working directory (in-progress runs only)",
            #         "operationId": "list_run_directory_contents",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #             {
            #                 "name": "run_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "responses": {"200": {"description": "Directory contents"}},
            #     },
            # },
            # "/jobs/{job_id}/": {
            #     "patch": {
            #         "summary": "Update job",
            #         "description": "Update job properties like name",
            #         "operationId": "update_job",
            #         "parameters": [
            #             {
            #                 "name": "job_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "properties": {
            #                             "name": {
            #                                 "type": "string",
            #                                 "description": "New job name",
            #                             },
            #                             "isLowPriority": {
            #                                 "type": "boolean",
            #                                 "description": "Priority setting",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {"200": {"description": "Job updated successfully"}},
            #     },
            # },
            # "/jobs/": {
            #     "delete": {
            #         "summary": "Delete multiple jobs",
            #         "description": "Delete multiple jobs at once (cannot delete running jobs)",
            #         "operationId": "delete_multiple_jobs",
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["ids"],
            #                         "properties": {
            #                             "ids": {
            #                                 "type": "array",
            #                                 "description": "Array of job IDs to delete",
            #                                 "items": {"type": "string"},
            #                             },
            #                             "deleteInputFiles": {
            #                                 "type": "boolean",
            #                                 "description": "If true, also delete associated input files",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {"204": {"description": "Jobs deleted successfully"}},
            #     },
            # },
            # "/files/": {
            #     "post": {
            #         "summary": "Create file from text content",
            #         "description": "Create a new file with text content (for MCP client compatibility). For binary files, use /files/contents/ with multipart/form-data.",
            #         "operationId": "create_text_file",
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "required": ["content", "filename"],
            #                         "properties": {
            #                             "content": {
            #                                 "type": "string",
            #                                 "description": "Text content of the file",
            #                             },
            #                             "filename": {
            #                                 "type": "string",
            #                                 "description": "Name of the file to create",
            #                             },
            #                             "typeId": {
            #                                 "type": "integer",
            #                                 "description": "File type: 1=input, 2=template, 3=parameter, 4=script, 5=output, 7=design variable, 8=case, 9=optimizer, 10=temporary",
            #                                 "enum": [1, 2, 3, 4, 5, 7, 8, 9, 10],
            #                                 "default": 1,
            #                             },
            #                             "current_folder_id": {
            #                                 "type": "string",
            #                                 "description": "ID of the Library folder to create the file in (optional, defaults to MyLibrary root folder)",
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {
            #             "201": {
            #                 "description": "Text file created successfully",
            #                 "content": {
            #                     "application/json": {
            #                         "schema": {
            #                             "type": "object",
            #                             "properties": {
            #                                 "typeId": {
            #                                     "type": "integer",
            #                                     "description": "File type ID",
            #                                 },
            #                                 "name": {
            #                                     "type": "string",
            #                                     "description": "File name",
            #                                 },
            #                                 "dateUploaded": {
            #                                     "type": "string",
            #                                     "format": "date-time",
            #                                     "description": "Upload timestamp",
            #                                 },
            #                                 "relativePath": {
            #                                     "type": "string",
            #                                     "description": "Relative path of the file",
            #                                 },
            #                                 "encodedEncryptionKey": {
            #                                     "type": "string",
            #                                     "description": "Encryption key for the file",
            #                                 },
            #                                 "downloadUrl": {
            #                                     "type": "string",
            #                                     "description": "URL to download the file",
            #                                 },
            #                                 "sharedWith": {
            #                                     "type": "array",
            #                                     "items": {"type": "string"},
            #                                     "description": "List of users the file is shared with",
            #                                 },
            #                                 "decryptedSize": {
            #                                     "type": "integer",
            #                                     "description": "File size in bytes",
            #                                 },
            #                                 "owner": {
            #                                     "type": "string",
            #                                     "description": "File owner email",
            #                                 },
            #                                 "path": {
            #                                     "type": "string",
            #                                     "description": "Full storage path",
            #                                 },
            #                                 "isUploaded": {
            #                                     "type": "boolean",
            #                                     "description": "Whether upload is complete",
            #                                 },
            #                                 "viewInBrowser": {
            #                                     "type": "boolean",
            #                                     "description": "Whether file can be viewed in browser",
            #                                 },
            #                                 "id": {
            #                                     "type": "string",
            #                                     "description": "Unique file identifier",
            #                                 },
            #                                 "isDeleted": {
            #                                     "type": "boolean",
            #                                     "description": "Whether file is deleted",
            #                                 },
            #                                 "md5": {
            #                                     "type": "string",
            #                                     "description": "MD5 hash of file content",
            #                                 },
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #     },
            # },
            # "/files/{file_id}/": {
            #     "patch": {
            #         "summary": "Update file metadata",
            #         "description": "Update metadata of an existing file such as name and type",
            #         "operationId": "update_file",
            #         "parameters": [
            #             {
            #                 "name": "file_id",
            #                 "in": "path",
            #                 "required": True,
            #                 "schema": {"type": "string"},
            #             },
            #         ],
            #         "requestBody": {
            #             "required": True,
            #             "content": {
            #                 "application/json": {
            #                     "schema": {
            #                         "type": "object",
            #                         "properties": {
            #                             "name": {
            #                                 "type": "string",
            #                                 "description": "New name for the file",
            #                             },
            #                             "typeId": {
            #                                 "type": "integer",
            #                                 "description": "New file type: 1=input, 2=template, 3=parameter, 4=script, 5=output, 7=design variable, 8=case, 9=optimizer, 10=temporary",
            #                                 "enum": [1, 2, 3, 4, 5, 7, 8, 9, 10],
            #                             },
            #                         },
            #                     },
            #                 },
            #             },
            #         },
            #         "responses": {
            #             "200": {"description": "File metadata updated successfully"},
            #         },
            #     },
            # },
        },
    }

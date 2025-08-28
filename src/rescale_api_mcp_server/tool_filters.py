import copy
from typing import Set

# Tools that are experimental and may not work correctly
EXPERIMENTAL_TOOLS: Set[str] = set()


def filter_experimental_tools(openapi_spec, include_experimental=False):
    """
    Filter out experimental tools if needed.

    Args:
        openapi_spec: Original OpenAPI specification
        include_experimental: Whether to include experimental tools

    Returns:
        Filtered OpenAPI specification
    """
    if include_experimental:
        return openapi_spec

    spec = copy.deepcopy(openapi_spec)
    paths_to_remove = []

    for path, methods in spec.get("paths", {}).items():
        methods_to_remove = []
        for method, endpoint in methods.items():
            operation_id = endpoint.get("operationId")
            summary = endpoint.get("summary", "")

            if operation_id in EXPERIMENTAL_TOOLS or "EXPERIMENTAL" in summary:
                methods_to_remove.append(method)

        # Remove filtered methods
        for method in methods_to_remove:
            del methods[method]

        # If no methods left, remove the entire path
        if not methods:
            paths_to_remove.append(path)

    # Remove empty paths
    for path in paths_to_remove:
        del spec["paths"][path]

    return spec

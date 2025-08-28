"""
Custom tools for Rescale MCP Server.
"""

import base64
import io
from typing import Any, Dict, Optional

import httpx


class CustomRescaleTools:
    """Custom tools for Rescale API operations."""

    # Blocked file extensions for security
    BLOCKED_EXTENSIONS = {
        ".exe",
        ".bat",
        ".cmd",
        ".com",
        ".scr",
        ".pif",
        ".vbs",
        ".js",
        ".jar",
        ".app",
        ".deb",
        ".rpm",
        ".dmg",
        ".pkg",
        ".msi",
        ".sh",
        ".bash",
        ".ps1",
        ".dll",
        ".so",
        ".dylib",
    }

    def __init__(self, base_url: str, token: str):
        """Initialize custom tools with API configuration."""
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.headers = {"Authorization": f"Token {token}"}

    def _is_safe_file(self, filename: str) -> bool:
        """
        Check if file is safe to upload by examining all possible extensions.
        This prevents bypass attacks using double extensions like 'safe.txt.exe'.
        """
        if not filename or not isinstance(filename, str):
            return False

        # Convert to lowercase for case-insensitive comparison
        filename_lower = filename.lower()

        # Check for any blocked extension in the entire filename
        # This catches both single extensions and double extensions
        for blocked_ext in self.BLOCKED_EXTENSIONS:
            if filename_lower.endswith(blocked_ext):
                return False

        # Additional check: split by dots and check each potential extension
        parts = filename_lower.split(".")
        if len(parts) > 1:
            # Check all parts after the first one as potential extensions
            for i in range(1, len(parts)):
                potential_extension = "." + parts[i]
                if potential_extension in self.BLOCKED_EXTENSIONS:
                    return False

        return True

    async def upload_file(
        self,
        file_content: str,
        filename: str,
        folder_id: Optional[str] = None,
        file_type_id: int = 1,
    ) -> Dict[str, Any]:
        """
        Upload a file to Rescale (text or base64-encoded binary).
        Blocks executable and potentially malicious file types.

        Args:
            file_content: File content as text or base64-encoded string
            filename: Name of the file
            folder_id: Optional folder ID (unused, for compatibility)
            file_type_id: File type (unused, for compatibility)

        Returns:
            Dict containing the upload response
        """
        try:
            # Security check
            if not self._is_safe_file(filename):
                return {
                    "success": False,
                    "error": f"File type blocked for security: {filename}",
                }

            # Try to decode as base64 first (for binary files)
            try:
                file_bytes = base64.b64decode(file_content, validate=True)
            except Exception:
                # If base64 decode fails, treat as text
                file_bytes = file_content.encode("utf-8")

            # Prepare multipart form data
            files = {"file": (filename, io.BytesIO(file_bytes))}
            data = {}

            if folder_id:
                data["current_folder_id"] = folder_id

            # Upload using v2 endpoint (works reliably)
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url.replace('/api/v3', '/api/v2')}/files/contents/",
                    headers=self.headers,
                    files=files,
                    data=data,
                    timeout=60.0,
                )

                if response.status_code == 201:
                    return {
                        "success": True,
                        "message": f"File '{filename}' uploaded successfully",
                        "data": response.json(),
                    }
                else:
                    return {
                        "success": False,
                        "error": f"Upload failed with status {response.status_code}",
                        "details": response.text,
                    }

        except Exception as e:
            return {
                "success": False,
                "error": f"Upload failed: {str(e)}",
            }


def register_custom_tools(server, base_url: str, token: str):
    """Register custom tools with the MCP server."""
    tools = CustomRescaleTools(base_url, token)

    @server.tool()
    async def upload_file(
        file_content: str,
        filename: str,
        folder_id: Optional[str] = None,
        file_type_id: int = 1,
    ) -> Dict[str, Any]:
        """Upload a file to Rescale platform (text or base64-encoded binary)."""
        return await tools.upload_file(file_content, filename, folder_id, file_type_id)

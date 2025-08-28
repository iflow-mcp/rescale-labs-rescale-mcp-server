"""Unit tests for custom tools module."""

from src.rescale_api_mcp_server.custom_tools import CustomRescaleTools


class TestCustomRescaleTools:
    """Test cases for CustomRescaleTools class."""

    class TestIsSafeFile:
        """Test cases for _is_safe_file method."""

        def setup_method(self):
            """Set up test fixtures."""
            self.tools = CustomRescaleTools("https://api.rescale.com/v3", "token")

        def test_safe_files(self):
            """Test that safe files are allowed."""
            safe_files = [
                "document.txt",
                "data.csv",
                "config.json",
                "image.png",
                "script.py",
                "readme.md",
                "data.xlsx",
                "presentation.pptx",
                "document.docx",
                "archive.zip",
                "data.tar.gz",
            ]
            for filename in safe_files:
                assert self.tools._is_safe_file(
                    filename,
                ), f"Safe file rejected: {filename}"

        def test_blocked_files(self):
            """Test that blocked file extensions are properly rejected."""
            blocked_files = [
                "malware.exe",
                "script.bat",
                "command.cmd",
                "program.com",
                "screen.scr",
                "program.pif",
                "script.vbs",
                "code.js",
                "program.jar",
                "application.app",
                "package.deb",
                "package.rpm",
                "installer.dmg",
                "installer.pkg",
                "installer.msi",
                "script.sh",
                "script.bash",
                "script.ps1",
                "library.dll",
                "library.so",
                "library.dylib",
            ]
            for filename in blocked_files:
                assert not self.tools._is_safe_file(
                    filename,
                ), f"Blocked file allowed: {filename}"

        def test_case_insensitive_blocking(self):
            """Test that blocking works regardless of case."""
            blocked_files = [
                "MALWARE.EXE",
                "Script.BAT",
            ]
            for filename in blocked_files:
                assert not self.tools._is_safe_file(
                    filename,
                ), f"Uppercase blocked file allowed: {filename}"

        def test_double_extension_blocking(self):
            """Test that double extension blocking works."""
            malicious_files = [
                "document.txt.exe",
                "data.csv.js",
                "config.json.sh",
                "image.png.dll",
                "archive.zip.scr",
                "backup.tar.gz.exe",
            ]
            for filename in malicious_files:
                assert not self.tools._is_safe_file(
                    filename,
                ), f"Double extension blocking failed: {filename}"

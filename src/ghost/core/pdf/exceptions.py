
from pathlib import Path


class PdfPasswordRequiredError(Exception):
    """Raised when an encrypted PDF requires a password."""

    def __init__(self, file_path: Path):
        self.file_path = file_path
        super().__init__(f"A password is required for: {file_path}")


class PdfPasswordError(Exception):
    """Raised when the supplied password cannot decrypt a PDF."""

    def __init__(self, file_path: Path):
        self.file_path = file_path
        super().__init__(f"The supplied password is incorrect for: {file_path}")

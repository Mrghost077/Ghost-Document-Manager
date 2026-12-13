from dataclasses import dataclass
from pathlib import Path
from collections.abc import Sequence
from contextlib import ExitStack

from pypdf import PdfReader, PdfWriter

from ghost.core.pdf.exceptions import (
    PdfPasswordError,
    PdfPasswordRequiredError,
)


@dataclass(frozen=True)
class MergeResult:
    """Represents the successful result of a PDF merge operation."""

    output_path: Path
    input_count: int
    page_count: int


def merge_pdfs(
    input_paths: Sequence[Path],
    output_path: Path,
    passwords: dict[Path, str] | None = None,
) -> MergeResult:
    """Merge multiple PDF files into a single PDF."""

    if not input_paths:
        raise ValueError("At least one PDF is required.")

    writer = PdfWriter()
    total_pages = 0

    with ExitStack() as stack:

        for input_path in input_paths:
            input_file = stack.enter_context(input_path.open("rb"))

            reader = PdfReader(input_file)

            if reader.is_encrypted:
                password = passwords.get(input_path) if passwords is not None else None

                if password is None:
                    raise PdfPasswordRequiredError(input_path)

                decryption_result = reader.decrypt(password)

                if decryption_result == 0:
                    raise PdfPasswordError(input_path)

            writer.append(reader)
            total_pages += len(reader.pages)

        with output_path.open("wb") as output_file:
            writer.write(output_file)

    return MergeResult(
        output_path=output_path,
        input_count=len(input_paths),
        page_count=total_pages,
    )
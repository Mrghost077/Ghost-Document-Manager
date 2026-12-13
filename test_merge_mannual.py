
from pathlib import Path

from ghost.core.pdf.merge import merge_pdfs
from ghost.core.pdf.exceptions import PdfPasswordRequiredError
from ghost.core.pdf.exceptions import PdfPasswordError


downloads = Path.home() / "Downloads"

input_files = [
    downloads / "Test_PDF 2.pdf",
    downloads / "Password_Protected_Test.pdf",
]

output_file = downloads / "Encrypted_Merge_Test.pdf"


try:
    result = merge_pdfs(
    input_files,
    output_file,
    passwords={
        downloads / "Password_Protected_Test.pdf": "ghost123"
    },
)
    print("PDF merge successful!")
    print(f"Total pages: {result.page_count}")

except PdfPasswordRequiredError as error:
    print(f"Password required for: {error.file_path}")

except PdfPasswordError as error:
    print(f"Incorrect password for: {error.file_path}")

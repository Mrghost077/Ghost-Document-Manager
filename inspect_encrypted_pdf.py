from pathlib import Path

from pypdf import PdfReader


pdf_path = Path.home() / "Downloads" / "Password_Protected_Test.pdf"

reader = PdfReader(pdf_path)

print(f"Is encrypted: {reader.is_encrypted}")

if reader.is_encrypted:
    result = reader.decrypt("noghost123")
    print(f"Decryption result: {result}")

try:
    page_count = len(reader.pages)
    print(f"Page count: {page_count}")

except Exception as error:
    print(f"Error: {error}")
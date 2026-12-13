from pathlib import Path

from pypdf import PdfWriter


output_path = Path.home() / "Downloads" / "Password_Protected_Test.pdf"

writer = PdfWriter()

writer.add_blank_page(width=612, height=792)

writer.encrypt(user_password="ghost123")

with output_path.open("wb") as output_file:
    writer.write(output_file)

print(f"Encrypted PDF created: {output_path}")
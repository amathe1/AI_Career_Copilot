from pathlib import Path

from parser.pdf_parser import parse_pdf
from parser.docx_parser import parse_docx
from parser.text_cleaner import clean_text
from pathlib import Path

def parse_document(file_path: str):

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        text = parse_pdf(file_path)

    elif extension == ".docx":
        text = parse_docx(file_path)

    else:
        raise ValueError(
            f"Unsupported file type: {extension}"
        )

    cleaned_text = clean_text(text)

    return {
        "file_name": Path(file_path).name,
        "file_type": extension,
        "character_count": len(cleaned_text),
        "content": cleaned_text
    }

from dataclasses import dataclass
from pathlib import Path

import fitz


@dataclass
class ExtractedPage:
    page_number: int
    text: str
    char_count: int


@dataclass
class PDFExtraction:
    filename: str
    page_count: int
    pages: list[ExtractedPage]
    warnings: list[str]


def clean_page_text(text: str) -> str:
    """
    Perform conservative text normalization.

    Preserve technical content such as code, symbols,
    mathematical expressions and punctuation.
    """

    text = text.replace("\x00", "")

    lines = text.splitlines()

    cleaned_lines = [
        line.strip()
        for line in lines
        if line.strip()
    ]

    return "\n".join(cleaned_lines)


def extract_pdf(pdf_path: Path) -> PDFExtraction:
    """
    Extract text from a PDF while preserving page numbers.
    """

    pdf_path = Path(pdf_path)

    # Validate the PDF file
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF does not exist: {pdf_path}"
        )
    # Validate the file extension
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(
            f"Expected a PDF file: {pdf_path}"
        )

    pages = []
    warnings = []

    try:
        with fitz.open(pdf_path) as document:

            if document.is_encrypted:
                raise ValueError(
                    "Encrypted PDFs are not supported yet."
                )

            page_count = len(document)

            if page_count == 0:
                raise ValueError(
                    "PDF contains no pages."
                )

            for page_index in range(page_count):
                page = document.load_page(page_index)

                raw_text = page.get_text("text")
                cleaned_text = clean_page_text(raw_text)

                page_number = page_index + 1

                if not cleaned_text:
                    warnings.append(
                        f"Page {page_number} contains no extractable text."
                    )

                pages.append(
                    ExtractedPage(
                        page_number=page_number,
                        text=cleaned_text,
                        char_count=len(cleaned_text),
                    )
                )

    except fitz.FileDataError as error:
        raise ValueError(
            f"Unable to open PDF: {pdf_path}"
        ) from error

    return PDFExtraction(
        filename=pdf_path.name,
        page_count=page_count,
        pages=pages,
        warnings=warnings,
    )

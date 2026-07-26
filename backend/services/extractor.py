"""
Extracts raw text from an uploaded file, based on its extension.

Supported: .pdf, .txt, .csv
"""

import os

import pandas as pd
import pdfplumber


class UnsupportedFileTypeError(Exception):
    pass


def extract_text(file_path: str) -> str:
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return _extract_pdf(file_path)
    elif ext == ".txt":
        return _extract_txt(file_path)
    elif ext == ".csv":
        return _extract_csv(file_path)
    else:
        raise UnsupportedFileTypeError(
            f"Unsupported file type '{ext}'. Supported: .pdf, .txt, .csv"
        )


def _extract_pdf(file_path: str) -> str:
    text_parts = []
    with pdfplumber.open(file_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text() or ""
            if page_text.strip():
                text_parts.append(f"[Page {page_num}]\n{page_text}")
    if not text_parts:
        raise ValueError("No extractable text found in PDF (it may be scanned/image-only).")
    return "\n\n".join(text_parts)


def _extract_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    if not content.strip():
        raise ValueError("TXT file is empty.")
    return content


def _extract_csv(file_path: str) -> str:
    df = pd.read_csv(file_path)
    if df.empty:
        raise ValueError("CSV file has no rows.")
    # Flatten to a readable text representation so it can be chunked/embedded
    # like any other document (row-by-row "col: value" pairs).
    lines = [f"Columns: {', '.join(df.columns.astype(str))}"]
    for i, row in df.iterrows():
        row_text = "; ".join(f"{col}: {row[col]}" for col in df.columns)
        lines.append(f"Row {i}: {row_text}")
    return "\n".join(lines)

from pathlib import Path
from pypdf import PdfReader

PDF_FOLDER = "data/pdfs"


def load_pdfs(folder):
    pages = []

    for path in Path(PDF_FOLDER).glob("*.pdf"):
        reader = PdfReader(path)

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            text = text.strip()

            if not text:
                continue

            pages.append({
                "text": text,
                "file": path.name,
                "page": page_number
            })

    return pages


if __name__ == "__main__":
    pages = load_pdfs(PDF_FOLDER)

    print("Pages loaded:", len(pages))
    print()
    first = pages[0]
    print("File:", first["file"])
    print("Page:", first["page"])
    print("Text preview:")
    print(first["text"][:300])
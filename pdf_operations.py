from pypdf import PdfReader, PdfWriter


def merge_pdfs(pdf_files, output_path):
    writer = PdfWriter()

    for pdf_file in pdf_files:
        reader = PdfReader(pdf_file)

        for page in reader.pages:
            writer.add_page(page)

    with open(output_path, "wb") as output:
        writer.write(output)


def extract_pages(pdf_file, page_numbers, output_path):
    reader = PdfReader(pdf_file)
    writer = PdfWriter()

    for page_num in page_numbers:
        if 0 <= page_num < len(reader.pages):
            writer.add_page(reader.pages[page_num])

    with open(output_path, "wb") as output:
        writer.write(output)


def parse_page_range(page_text):

    page_text = page_text.strip()

    if not page_text:
        raise ValueError("Please enter page numbers.")

    pages = []

    parts = page_text.split(",")

    for part in parts:

        part = part.strip()

        if not part:
            continue

        if "-" in part:

            start, end = map(int, part.split("-"))

            if start > end:
                raise ValueError("Invalid range. Example: 2-5")

            pages.extend(range(start - 1, end))

        else:

            pages.append(int(part) - 1)

    return sorted(set(pages))
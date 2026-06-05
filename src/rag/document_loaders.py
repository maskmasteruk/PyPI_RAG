print("Loading Document Loader")
import os.path
from langchain_core.documents import Document
import pypdf
import docx
import openpyxl
from pptx import Presentation

def load_from_file(file_object, file_extension):
    """Parses a file-like byte object based on its file extension."""
    file_object.seek(0)
    documents = []
    ext = file_extension.lower()

    if ext == ".pdf":
        reader = pypdf.PdfReader(file_object)
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            documents.append(Document(
                page_content=text,
                metadata={"source": "file_object", "page": page_num + 1}
            ))

    elif ext == ".docx":
        doc = docx.Document(file_object)
        full_text = "\n".join([para.text for para in doc.paragraphs])
        documents.append(Document(
            page_content=full_text,
            metadata={"source": "file_object"}
        ))

    elif ext in [".txt", ".md", ".csv"]:
        text_content = file_object.read().decode("utf-8", errors="ignore")
        documents.append(Document(
            page_content=text_content,
            metadata={"source": "file_object"}
        ))

    elif ext == ".xlsx":
        wb = openpyxl.load_workbook(file_object, data_only=True)
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            sheet_lines = []
            for row in sheet.iter_rows(values_only=True):
                # Filter out completely empty spreadsheet rows
                row_str = " | ".join([str(cell) for cell in row if cell is not None])
                if row_str.strip():
                    sheet_lines.append(row_str)

            documents.append(Document(
                page_content="\n".join(sheet_lines),
                metadata={"source": "file_object", "sheet": sheet_name}
            ))

    elif ext == ".pptx":
        prs = Presentation(file_object)
        for slide_num, slide in enumerate(prs.slides):
            slide_text = []
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    slide_text.append(shape.text)

            documents.append(Document(
                page_content="\n".join(slide_text),
                metadata={"source": "file_object", "slide": slide_num + 1}
            ))

    else:
        raise ValueError(f"Unsupported file format extension: {ext}")

    return documents


def load_from_file_path(path):
    if os.path.exists(path):
        _, ext = os.path.splitext(path)
        with open(path, "rb") as file:
            return load_from_file(file, ext)
    else:
        print(f"Path not found. Specified Path: {path}")
        return None

print("Loaded Document Loader")

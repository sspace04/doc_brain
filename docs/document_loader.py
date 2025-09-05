# document_loader.py
import fitz  # PyMuPDF
import docx

class DocumentLoader:
    def extract_text(self, filepath):
        if filepath.endswith(".pdf"):
            return self._extract_pdf(filepath)
        elif filepath.endswith(".docx"):
            return self._extract_docx(filepath)
        elif filepath.endswith(".txt"):
            return self._extract_txt(filepath)
        return None

    def _extract_pdf(self, filepath):
        text = ""
        doc = fitz.open(filepath)
        for page in doc:
            text += page.get_text()
        return text

    def _extract_docx(self, filepath):
        doc = docx.Document(filepath)
        return "\n".join([p.text for p in doc.paragraphs])

    def _extract_txt(self, filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()

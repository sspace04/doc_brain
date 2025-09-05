# document_loader.py
import fitz  # PyMuPDF
import docx
import pandas as pd

class DocumentLoader:
    def extract_text(self, filepath):
        if filepath.endswith(".pdf"):
            return self._extract_pdf(filepath)
        elif filepath.endswith(".docx"):
            return self._extract_docx(filepath)
        elif filepath.endswith(".txt"):
            return self._extract_txt(filepath)
        elif filepath.endswith(".xlsx") or filepath.endswith(".xls"):
            return self._extract_excel(filepath)
        elif filepath.endswith(".csv"):
            return self._extract_csv(filepath)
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

    def _extract_excel(self, filepath):
        # Leer todas las hojas de un Excel
        excel_data = pd.read_excel(filepath, sheet_name=None, engine="openpyxl")
        text = ""
        for sheet, df in excel_data.items():
            text += f"\n--- Hoja: {sheet} ---\n"
            text += df.to_string(index=False)  # Convertir la tabla a texto
        return text

    def _extract_csv(self, filepath):
        df = pd.read_csv(filepath)
        return df.to_string(index=False)

# main.py
import os
from document_loader import DocumentLoader
from db_manager import DBManager
from ai_processor import AIProcessor

def main():
    print("🧠 Iniciando cerebro documental...")

    # Inicialización
    loader = DocumentLoader()
    db = DBManager("documents.db")
    ai = AIProcessor()

    # 1. Cargar documentos desde carpeta
    folder = "docs/"
    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        text = loader.extract_text(path)
        if text:
            print(f"✅ Documento cargado: {file}")
            doc_id = db.insert_document(file, text)

            # 2. Procesar con IA
            summary = ai.summarize(text)
            categories = ai.classify(text)
            embedding = ai.embed(text)

            # 3. Guardar resultados en DB
            db.save_ai_results(doc_id, summary, categories, embedding)

    # 4. Análisis global
    print("📊 Generando reporte global...")
    all_texts = db.get_all_texts()
    global_summary = ai.summarize(" ".join(all_texts))
    print("\n=== Resumen Global ===\n")
    print(global_summary)

if __name__ == "__main__":
    main()

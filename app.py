# app.py
import streamlit as st
import os
import numpy as np
from numpy.linalg import norm
from document_loader import DocumentLoader
from db_manager import DBManager
from ai_processor import AIProcessor

# Inicialización
loader = DocumentLoader()
db = DBManager("documents.db")
ai = AIProcessor()

st.set_page_config(page_title="Cerebro Documental", layout="wide")
st.title("🧠 Cerebro Documental con IA")

# 📌 Subir archivos directamente
uploaded_files = st.file_uploader("📂 Sube tus documentos", type=["pdf", "docx", "txt", "xlsx", "csv"], accept_multiple_files=True)

if uploaded_files:
    for uploaded in uploaded_files:
        # Guardar archivo en docs/
        path = os.path.join("docs", uploaded.name)
        with open(path, "wb") as f:
            f.write(uploaded.getbuffer())

        # Procesar documento
        text = loader.extract_text(path)
        if text:
            st.success(f"✅ Documento cargado: {uploaded.name}")
            doc_id = db.insert_document(uploaded.name, text)

            summary = ai.summarize(text)
            categories = ai.classify(text)
            embedding = ai.embed(text)

            db.save_ai_results(doc_id, summary, categories, embedding)

# 📊 Mostrar documentos en la base
st.header("📚 Documentos en la base de datos")

docs = db.get_all_texts()
if docs:
    st.write(f"Actualmente hay {len(docs)} documentos cargados.")
    if st.button("🔎 Generar Resumen Global"):
        global_summary = ai.summarize(" ".join(docs))
        st.subheader("Resumen Global")
        st.write(global_summary)
else:
    st.info("Aún no hay documentos cargados. Sube uno para comenzar.")

# 🔎 Buscador semántico
st.header("🔍 Búsqueda Semántica")
query = st.text_input("Escribe tu consulta (ej: 'facturas de enero', 'contratos de clientes'):")

if query:
    query_emb = ai.embed(query)

    # Recuperar documentos y calcular similitud coseno
    docs = db.get_all_docs_with_embeddings()
    best_doc = None
    best_score = -1

    for doc in docs:
        if doc["embedding"] is not None:
            sim = np.dot(query_emb, doc["embedding"]) / (norm(query_emb) * norm(doc["embedding"]))
            if sim > best_score:
                best_score = sim
                best_doc = doc

    if best_doc:
        st.subheader(f"📄 Documento más relevante: {best_doc['filename']}")
        st.write(f"**Categorías:** {best_doc['categories']}")
        st.write(f"**Resumen:** {best_doc['summary']}")
        st.write("---")
        with st.expander("Ver contenido completo"):
            st.write(best_doc["content"])

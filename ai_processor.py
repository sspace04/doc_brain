# ai_processor.py
import os
from openai import OpenAI
from sentence_transformers import SentenceTransformer

class AIProcessor:
    def __init__(self):
        # Cliente de OpenAI usando tu API Key (tomada de las variables de entorno)
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

    def summarize(self, text):
        """Genera un resumen del texto con GPT-5"""
        response = self.client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "Eres un analista que resume documentos."},
                {"role": "user", "content": text[:4000]}
            ]
        )
        return response.choices[0].message.content

    def classify(self, text):
        """Clasifica el texto en categorías temáticas"""
        response = self.client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "Clasifica este documento en categorías separadas por comas."},
                {"role": "user", "content": text[:4000]}
            ]
        )
        return response.choices[0].message.content.split(",")

    def embed(self, text):
        """Convierte el texto en un vector numérico (embedding)"""
        return self.embedding_model.encode(text).tolist()

    def generate_document(self, prompt, context):
        """Genera un documento nuevo basado en el prompt y el contenido existente"""
        response = self.client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "Eres un asistente que genera documentos estructurados y claros basados en información proporcionada."},
                {"role": "user", "content": f"Contexto de los documentos:\n{context[:6000]}\n\nSolicitud: {prompt}"}
            ]
        )
        return response.choices[0].message.content

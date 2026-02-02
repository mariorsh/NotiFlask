from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
# CORS permite que cualquier origen consuma la API (útil para pruebas)
CORS(app)

# Datos simulados de noticias
noticias = [
    {
        "id": 1,
        "titulo": "Lanzamiento de Android 15",
        "contenido": "Google anuncia nuevas funciones de privacidad y rendimiento en la última versión.",
        "autor": "Ana Tech",
        "imagenUrl": "https://picsum.photos/seed/android/400/200",
        "fecha": "2023-10-25"
    },
    {
        "id": 2,
        "titulo": "Jetpack Compose revoluciona la UI",
        "contenido": "El desarrollo de interfaces nativas nunca fue tan rápido e intuitivo.",
        "autor": "Carlos Dev",
        "imagenUrl": "https://picsum.photos/seed/compose/400/200",
        "fecha": "2023-10-26"
    },
    {
        "id": 3,
        "titulo": "IA en dispositivos móviles",
        "contenido": "Cómo los procesadores neuronales están cambiando las apps móviles.",
        "autor": "Elena AI",
        "imagenUrl": "https://picsum.photos/seed/ai/400/200",
        "fecha": "2023-10-27"
    }
]

@app.route('/')
def home():
    return "API de Noticias funcionando. Ve a /api/news"

# Endpoint 1: Obtener todas las noticias
@app.route('/api/news', methods=['GET'])
def get_news():
    return jsonify(noticias)

# Endpoint 2: Obtener una noticia por ID (para la vista de detalle en Android)
@app.route('/api/news/<int:id>', methods=['GET'])
def get_news_detail(id):
    noticia = next((n for n in noticias if n["id"] == id), None)
    if noticia:
        return jsonify(noticia)
    else:
        return jsonify({"error": "Noticia no encontrada"}), 404

# Necesario para ejecución local
if __name__ == '__main__':
    app.run(debug=True)
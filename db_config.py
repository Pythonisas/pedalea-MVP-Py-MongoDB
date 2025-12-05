"""
Configuración compartida de MongoDB
"""

from pymongo import MongoClient, ASCENDING
import os

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')

def get_db():
    """Retorna la base de datos y la colección de bikes"""
    client = MongoClient(MONGO_URI)
    db = client['bike_shop']
    bikes_collection = db['bikes']

    # Crear índices para búsquedas eficientes
    bikes_collection.create_index([('brand', ASCENDING)])
    bikes_collection.create_index([('price', ASCENDING)])

    return db, bikes_collection

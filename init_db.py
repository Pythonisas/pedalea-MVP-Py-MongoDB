#!/usr/bin/env python3
"""
Script para inicializar la base de datos con datos de ejemplo
Ejecutar: python3 init_db.py
"""

from pymongo import MongoClient
from datetime import datetime

# Conectar a MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['bike_shop']
bikes_collection = db['bikes']

# Limpiar colección existente
bikes_collection.delete_many({})

# Datos de ejemplo
sample_bikes = [
    {
        'brand': 'Trek',
        'model': 'Marlin 7',
        'price': 899.99,
        'stock': 5,
        'description': 'Mountain bike ideal para senderos y uso diario',
        'created_at': datetime.utcnow()
    },
    {
        'brand': 'Specialized',
        'model': 'Rockhopper',
        'price': 750.00,
        'stock': 3,
        'description': 'MTB versátil con excelente relación calidad-precio',
        'created_at': datetime.utcnow()
    },
    {
        'brand': 'Giant',
        'model': 'Contend 3',
        'price': 1200.00,
        'stock': 2,
        'description': 'Bicicleta de carretera perfecta para comenzar',
        'created_at': datetime.utcnow()
    },
    {
        'brand': 'Cannondale',
        'model': 'Trail 8',
        'price': 650.00,
        'stock': 7,
        'description': 'Mountain bike resistente para aventuras',
        'created_at': datetime.utcnow()
    },
    {
        'brand': 'Scott',
        'model': 'Speedster 40',
        'price': 1500.00,
        'stock': 1,
        'description': 'Road bike de alto rendimiento',
        'created_at': datetime.utcnow()
    }
]

# Insertar datos
result = bikes_collection.insert_many(sample_bikes)

print("✅ Base de datos inicializada")
print(f"📦 Insertadas {len(result.inserted_ids)} bicicletas")
print("\nBicicletas creadas:")
for i, bike in enumerate(sample_bikes, 1):
    print(f"  {i}. {bike['brand']} {bike['model']} - {bike['price']}€")

print("\n🚀 Ahora puedes ejecutar: python3 bike_shop_api.py")

#!/usr/bin/env python3
"""
Script para inicializar la base de datos con datos de ejemplo
"""

from db_config import get_db

db, bikes_collection = get_db()

# Limpiar colección existente
bikes_collection.delete_many({})

# Datos de ejemplo
sample_bikes = [
    {
        'brand': 'Trek',
        'model': 'Marlin 7',
        'price': 899.99,
        'stock': 5,
        'description': 'Mountain bike ideal para senderos y uso diario'
    },
    {
        'brand': 'Specialized',
        'model': 'Rockhopper',
        'price': 750.00,
        'stock': 3,
        'description': 'MTB versátil con excelente relación calidad-precio'
    },
    {
        'brand': 'Giant',
        'model': 'Contend 3',
        'price': 1200.00,
        'stock': 2,
        'description': 'Bicicleta de carretera perfecta para comenzar'
    },
    {
        'brand': 'Cannondale',
        'model': 'Trail 8',
        'price': 650.00,
        'stock': 7,
        'description': 'Mountain bike resistente para aventuras'
    },
    {
        'brand': 'Scott',
        'model': 'Speedster 40',
        'price': 1500.00,
        'stock': 1,
        'description': 'Road bike de alto rendimiento'
    }
]

# Insertar datos
result = bikes_collection.insert_many(sample_bikes)
print(f"Base de datos inicializada con {len(result.inserted_ids)} bicicletas")

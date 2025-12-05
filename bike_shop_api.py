#!/usr/bin/env python3
"""
Bike Shop API - Backend REST con Flask y MongoDB
Arquitectura: Stateless REST API + CORS habilitado
Seguridad: Validación de entrada, sin confianza en cliente
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient, ASCENDING, errors
from bson.objectid import ObjectId
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)  # Habilita peticiones cross-origin del frontend

# Configuración MongoDB
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
client = MongoClient(MONGO_URI)
db = client['bike_shop']
bikes_collection = db['bikes']

# Crear índices para búsquedas eficientes
bikes_collection.create_index([('brand', ASCENDING)])
bikes_collection.create_index([('price', ASCENDING)])

# ============ Funciones Puras (Functional Programming) ============

def validate_bike_data(data):
    """Validación pura: recibe data, retorna (bool, mensaje)"""
    required_fields = ['brand', 'model', 'price', 'stock']
    
    if not all(field in data for field in required_fields):
        return False, f"Campos requeridos: {', '.join(required_fields)}"
    
    if not isinstance(data['price'], (int, float)) or data['price'] <= 0:
        return False, "El precio debe ser un número positivo"
    
    if not isinstance(data['stock'], int) or data['stock'] < 0:
        return False, "El stock debe ser un entero no negativo"
    
    return True, "OK"

def serialize_bike(bike_doc):
    """Transforma documento MongoDB a JSON serializable"""
    if not bike_doc:
        return None
    
    bike_doc['_id'] = str(bike_doc['_id'])
    return bike_doc

def filter_bikes(bikes, min_price=None, max_price=None, brand=None):
    """Filtrado funcional de bicicletas (pure function)"""
    filtered = bikes
    
    if min_price is not None:
        filtered = [b for b in filtered if b['price'] >= min_price]
    
    if max_price is not None:
        filtered = [b for b in filtered if b['price'] <= max_price]
    
    if brand:
        filtered = [b for b in filtered if brand.lower() in b['brand'].lower()]
    
    return filtered

# ============ Endpoints REST ============

@app.route('/api/bikes', methods=['GET'])
def get_bikes():
    """GET /api/bikes?min_price=100&max_price=1000&brand=trek"""
    try:
        # Query params opcionales
        min_price = request.args.get('min_price', type=float)
        max_price = request.args.get('max_price', type=float)
        brand = request.args.get('brand', type=str)
        
        # Obtener todas las bicis de MongoDB
        bikes = list(bikes_collection.find())
        bikes = list(map(serialize_bike, bikes))
        
        # Aplicar filtros (funcional)
        bikes = filter_bikes(bikes, min_price, max_price, brand)
        
        return jsonify(bikes), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bikes/<bike_id>', methods=['GET'])
def get_bike(bike_id):
    """GET /api/bikes/507f1f77bcf86cd799439011"""
    try:
        bike = bikes_collection.find_one({'_id': ObjectId(bike_id)})
        
        if not bike:
            return jsonify({'error': 'Bicicleta no encontrada'}), 404
        
        return jsonify(serialize_bike(bike)), 200
    
    except errors.InvalidId:
        return jsonify({'error': 'ID inválido'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bikes', methods=['POST'])
def create_bike():
    """POST /api/bikes con JSON body"""
    try:
        data = request.get_json()
        
        # NUNCA confiar en el cliente: validar siempre
        is_valid, message = validate_bike_data(data)
        if not is_valid:
            return jsonify({'error': message}), 400
        
        # Preparar documento
        bike_doc = {
            'brand': data['brand'].strip(),
            'model': data['model'].strip(),
            'price': float(data['price']),
            'stock': int(data['stock']),
            'description': data.get('description', '').strip(),
            'created_at': datetime.utcnow()
        }
        
        result = bikes_collection.insert_one(bike_doc)
        bike_doc['_id'] = str(result.inserted_id)
        
        return jsonify(bike_doc), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bikes/<bike_id>', methods=['PUT'])
def update_bike(bike_id):
    """PUT /api/bikes/507f1f77bcf86cd799439011"""
    try:
        data = request.get_json()
        
        # Validar datos
        is_valid, message = validate_bike_data(data)
        if not is_valid:
            return jsonify({'error': message}), 400
        
        update_doc = {
            'brand': data['brand'].strip(),
            'model': data['model'].strip(),
            'price': float(data['price']),
            'stock': int(data['stock']),
            'description': data.get('description', '').strip(),
            'updated_at': datetime.utcnow()
        }
        
        result = bikes_collection.update_one(
            {'_id': ObjectId(bike_id)},
            {'$set': update_doc}
        )
        
        if result.matched_count == 0:
            return jsonify({'error': 'Bicicleta no encontrada'}), 404
        
        return jsonify({'message': 'Actualizado correctamente'}), 200
    
    except errors.InvalidId:
        return jsonify({'error': 'ID inválido'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bikes/<bike_id>', methods=['DELETE'])
def delete_bike(bike_id):
    """DELETE /api/bikes/507f1f77bcf86cd799439011"""
    try:
        result = bikes_collection.delete_one({'_id': ObjectId(bike_id)})
        
        if result.deleted_count == 0:
            return jsonify({'error': 'Bicicleta no encontrada'}), 404
        
        return jsonify({'message': 'Eliminado correctamente'}), 200
    
    except errors.InvalidId:
        return jsonify({'error': 'ID inválido'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Verificar estado del servicio y conexión a MongoDB"""
    try:
        # Ping a MongoDB
        client.admin.command('ping')
        return jsonify({
            'status': 'ok',
            'database': 'connected',
            'timestamp': datetime.utcnow().isoformat()
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'error',
            'database': 'disconnected',
            'error': str(e)
        }), 503

if __name__ == '__main__':
    print("🚲 Bike Shop API iniciando...")
    print(f"📦 MongoDB: {MONGO_URI}")
    print("🌐 CORS habilitado para desarrollo")
    app.run(host='0.0.0.0', port=5000, debug=True)

#!/usr/bin/env python3
"""
Bike Shop API - Backend REST con Flask y MongoDB
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import errors
from bson.objectid import ObjectId
from db_config import get_db

app = Flask(__name__)
CORS(app)

db, bikes_collection = get_db()

def validate_bike_data(data):
    """Valida los datos de entrada"""
    required_fields = ['brand', 'model', 'price', 'stock']

    if not all(field in data for field in required_fields):
        return False, f"Campos requeridos: {', '.join(required_fields)}"

    if not isinstance(data['price'], (int, float)) or data['price'] <= 0:
        return False, "El precio debe ser un número positivo"

    if not isinstance(data['stock'], int) or data['stock'] < 0:
        return False, "El stock debe ser un entero no negativo"

    return True, "OK"

def prepare_bike_document(data):
    """Prepara un documento de bicicleta desde los datos del request"""
    return {
        'brand': data['brand'].strip(),
        'model': data['model'].strip(),
        'price': float(data['price']),
        'stock': int(data['stock']),
        'description': data.get('description', '').strip()
    }

# ============ Endpoints REST ============

@app.route('/api/bikes', methods=['GET'])
def get_bikes():
    """GET /api/bikes?min_price=100&max_price=1000&brand=trek"""
    try:
        # Construir query de MongoDB basado en parámetros
        query = {}

        brand = request.args.get('brand', type=str)
        if brand:
            query['brand'] = {'$regex': brand, '$options': 'i'}

        min_price = request.args.get('min_price', type=float)
        max_price = request.args.get('max_price', type=float)
        if min_price is not None or max_price is not None:
            query['price'] = {}
            if min_price is not None:
                query['price']['$gte'] = min_price
            if max_price is not None:
                query['price']['$lte'] = max_price

        # Ejecutar query y convertir ObjectId a string
        bikes = list(bikes_collection.find(query))
        for bike in bikes:
            bike['_id'] = str(bike['_id'])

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

        bike['_id'] = str(bike['_id'])
        return jsonify(bike), 200

    except errors.InvalidId:
        return jsonify({'error': 'ID inválido'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bikes', methods=['POST'])
def create_bike():
    """POST /api/bikes con JSON body"""
    try:
        data = request.get_json()

        is_valid, message = validate_bike_data(data)
        if not is_valid:
            return jsonify({'error': message}), 400

        bike_doc = prepare_bike_document(data)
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

        is_valid, message = validate_bike_data(data)
        if not is_valid:
            return jsonify({'error': message}), 400

        update_doc = prepare_bike_document(data)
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
        db.command('ping')
        return jsonify({'status': 'ok', 'database': 'connected'}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'database': 'disconnected', 'error': str(e)}), 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

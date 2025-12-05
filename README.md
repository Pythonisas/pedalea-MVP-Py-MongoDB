# 🚲 Bike Shop - MVP MongoDB + Flask + Vanilla JS

Sistema CRUD completo para gestión de tienda de bicicletas.

## 📐 Arquitectura


```
┌─────────────────┐      HTTP/REST      ┌─────────────────┐
│   Frontend      │ ◄─────────────────► │   Backend API   │
│  HTML+CSS+JS    │     JSON/fetch      │   Python+Flask  │
└─────────────────┘                     └─────────────────┘
                                              │
                                              ▼
                                        ┌──────────┐
                                        │ MongoDB  │
                                        └──────────┘
```

### Principios aplicados:

- **KISS**: Código simple, sin frameworks frontend
- **Unix Philosophy**: Cada componente hace una cosa bien
- **Separación**: Frontend ≠ Backend ≠ Database
- **Seguridad**: NUNCA confiar en el cliente, validar en servidor

## 🔧 Instalación

### 1. Instalar MongoDB

```bash
# Debian/Ubuntu
sudo apt update
sudo apt install -y mongodb-org

# Iniciar servicio
sudo systemctl start mongod
sudo systemctl enable mongod

# Verificar
mongosh --eval "db.version()"
```

### 2. Instalar dependencias Python

```bash
pip3 install -r requirements.txt
```

### 3. Inicializar base de datos

```bash
python3 init_db.py
```

## 🚀 Ejecución

### Terminal 1: Backend API

```bash
python3 bike_shop_api.py
```

Salida esperada:
```
🚲 Bike Shop API iniciando...
📦 MongoDB: mongodb://localhost:27017/
🌐 CORS habilitado para desarrollo
 * Running on http://0.0.0.0:5000
```

### Terminal 2: Frontend (servidor HTTP simple)

```bash
python3 -m http.server 8000
```

### Acceder

Abrir navegador en: **http://localhost:8000**

## 🧪 Testing Manual

### Verificar salud de la API:

```bash
curl http://localhost:5000/api/health
```

### Obtener todas las bicis:

```bash
curl http://localhost:5000/api/bikes
```

### Crear bicicleta:

```bash
curl -X POST http://localhost:5000/api/bikes \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Orbea",
    "model": "Orca M30",
    "price": 2500.00,
    "stock": 2,
    "description": "Road bike profesional"
  }'
```

### Buscar por marca:

```bash
curl "http://localhost:5000/api/bikes?brand=trek"
```

### Filtrar por precio:

```bash
curl "http://localhost:5000/api/bikes?min_price=500&max_price=1000"
```

## 📁 Estructura del Proyecto

```
.
├── bike_shop_api.py    # Backend REST API (Flask + MongoDB)
├── index.html          # Frontend SPA (HTML5+CSS3+Vanilla JS)
├── init_db.py          # Script inicialización BD
├── requirements.txt    # Dependencias Python
└── README.md           # Este archivo
```

## 🎯 Funcionalidades

### Backend (Python + Flask)

- ✅ CRUD completo (Create, Read, Update, Delete)
- ✅ Validación de entrada en servidor
- ✅ Filtros: marca, precio mínimo/máximo
- ✅ Índices MongoDB para búsquedas eficientes
- ✅ CORS habilitado para desarrollo
- ✅ Health check endpoint
- ✅ Manejo de errores robusto
- ✅ Funciones puras (paradigma funcional)

### Frontend (Vanilla JS)

- ✅ Interfaz responsive
- ✅ Búsqueda y filtros dinámicos
- ✅ Modal para crear/editar
- ✅ Confirmación antes de eliminar
- ✅ Feedback visual de operaciones
- ✅ Manejo de errores UI
- ✅ Fetch API (async/await)
- ✅ No frameworks, solo ES6+

## 🎓 Conceptos Pedagógicos

### 1. Arquitectura Cliente-Servidor

**Frontend (navegador)** NO puede acceder directamente a MongoDB porque:

- MongoDB usa protocolo binario (no HTTP)
- Expondrías credenciales al cliente
- Zero-trust: nunca confiar en código cliente

**Flujo correcto:**

```
Browser → fetch() → Flask API → validación → MongoDB
```

### 2. REST API

| Método | Ruta             | Acción            |
|--------|------------------|-------------------|
| GET    | /api/bikes       | Listar todas      |
| GET    | /api/bikes/:id   | Obtener una       |
| POST   | /api/bikes       | Crear nueva       |
| PUT    | /api/bikes/:id   | Actualizar        |
| DELETE | /api/bikes/:id   | Eliminar          |

### 3. Validación en Backend

```python
# NUNCA confiar en el cliente
def validate_bike_data(data):
    if not all(field in data for field in required_fields):
        return False, "Campos requeridos"
    
    if data['price'] <= 0:
        return False, "Precio inválido"
    
    return True, "OK"
```

### 4. Programación Funcional

```python
# Función pura: entrada → salida (sin efectos colaterales)
def filter_bikes(bikes, min_price=None, max_price=None):
    filtered = bikes
    
    if min_price:
        filtered = [b for b in filtered if b['price'] >= min_price]
    
    return filtered
```

```javascript
// Pure functions en frontend
const formatPrice = price => `${parseFloat(price).toFixed(2)} €`;
const renderBikes = bikes => bikes.map(createBikeCard).join('');
```

## 🔐 Seguridad

1. **CORS**: Configurado solo para desarrollo
2. **Validación**: Todos los inputs validados en backend
3. **ObjectId**: Validación de IDs MongoDB
4. **Sanitización**: `.strip()` en strings de entrada
5. **Type Coercion**: Conversión explícita de tipos

## 🧩 Extensiones Propuestas

1. **Autenticación**: JWT tokens
2. **Paginación**: Limit/offset en queries
3. **Imágenes**: Upload y storage
4. **Categorías**: Taxonomía de productos
5. **Ventas**: Sistema de pedidos
6. **Tests**: pytest + unittest

## 📚 Referencias

- [MDN - Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PyMongo Tutorial](https://pymongo.readthedocs.io/)
- [MongoDB Manual](https://www.mongodb.com/docs/manual/)

## 🐛 Troubleshooting

### MongoDB no arranca

```bash
sudo systemctl status mongod
sudo journalctl -u mongod -n 50
```

### CORS errors

Verificar que Flask CORS esté habilitado y el backend ejecutándose.

### Puerto ocupado

```bash
# Cambiar puerto en bike_shop_api.py
app.run(host='0.0.0.0', port=5001)  # Usar 5001 en vez de 5000
```

---

**Autor**: Sistema educativo KISS + Unix Philosophy  
**Licencia**: MIT  
**Stack**: MongoDB + Python/Flask + HTML5/CSS3/Vanilla JS

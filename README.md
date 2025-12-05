# Bike Shop - MVP

Sistema CRUD simple para gestión de inventario de bicicletas.

**Stack:** MongoDB + Flask + Vanilla JavaScript

## Arquitectura

```
Frontend (HTML/CSS/JS) ←→ REST API (Flask) ←→ MongoDB
```

### Principios

- **KISS**: Simple y directo
- **Separación de responsabilidades**: Frontend ≠ Backend ≠ Database
- **Validación en servidor**: Nunca confiar en el cliente

## Instalación

1. **Instalar MongoDB** (si no está instalado)
2. **Instalar dependencias:**
   ```bash
   pip3 install -r requirements.txt
   ```
3. **Inicializar BD:**
   ```bash
   python3 init_db.py
   ```

## Ejecución

**Terminal 1 - Backend:**
```bash
python3 bike_shop_api.py
```

**Terminal 2 - Frontend:**
```bash
python3 -m http.server 8000
```

**Acceder:** http://localhost:8000

## API Endpoints

| Método | Ruta             | Descripción       |
|--------|------------------|-------------------|
| GET    | /api/bikes       | Listar (con filtros opcionales) |
| GET    | /api/bikes/:id   | Obtener una       |
| POST   | /api/bikes       | Crear             |
| PUT    | /api/bikes/:id   | Actualizar        |
| DELETE | /api/bikes/:id   | Eliminar          |
| GET    | /api/health      | Estado del servicio |

**Filtros:** `?brand=trek&min_price=500&max_price=1000`

## Estructura del Proyecto

```
.
├── bike_shop_api.py    # Backend REST API
├── db_config.py        # Configuración MongoDB compartida
├── index.html          # Frontend SPA
├── init_db.py          # Script inicialización BD
├── requirements.txt    # Dependencias
├── .gitignore          # Archivos ignorados
└── .env.example        # Ejemplo configuración
```

## Características

**Backend:**
- CRUD completo
- Validación de datos en servidor
- Filtros por marca y rango de precio
- Índices MongoDB para búsquedas eficientes
- Queries MongoDB directas (sin filtrado en memoria)

**Frontend:**
- Interfaz responsive
- Búsqueda y filtros dinámicos
- Modal para crear/editar
- Feedback visual de operaciones

## Configuración

Crear archivo `.env` (opcional):
```bash
cp .env.example .env
# Editar MONGO_URI si es necesario
```

## Licencia

MIT

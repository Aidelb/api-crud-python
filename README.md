# API CRUD en Python

API REST hecha con Flask que permite agregar, buscar, actualizar y eliminar registros.

## Cómo ejecutarla
1. Instalar dependencias: pip install -r requirements.txt
2. Ejecutar: python app.py
3. Probar con Postman en http://127.0.0.1:5000/registros

## Endpoints
- POST /registros: agregar
- GET /registros: buscar todos
- GET /registros/<id>: buscar uno
- PUT /registros/<id>: actualizar
- DELETE /registros/<id>: eliminar
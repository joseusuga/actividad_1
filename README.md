# Agenda de Tareas — FastAPI (CRUD en memoria)

API minimalista para gestionar una **Agenda de Tareas** con FastAPI, usando **almacenamiento en memoria** (diccionario) y los endpoints básicos: listar, crear, obtener por ID, actualizar y eliminar.

## 🔧 Requisitos técnicos del profe
- `main.py` con `FastAPI()` y endpoints `GET`, `POST`, `PUT`, `DELETE`.
- Estructura en memoria (listas/diccionarios).
- Endpoints principales siguiendo el patrón `/, /tareas, /tareas/{id}`.
- Probar con `uvicorn main:app --reload`.
- Validar en `http://localhost:8000` y `http://localhost:8000/docs`.
- Probar con Postman o Thunder Client.
- Documentar el uso en este `README.md` (endpoints y ejemplos).

---

## ▶️ Cómo ejecutar (paso a paso)

1. **(Opcional) Crear y activar un entorno virtual**
   ```bash
   # Windows PowerShell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   # Linux/Mac
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Levantar el servidor en modo recarga**
   ```bash
   uvicorn main:app --reload
   ```

4. **Probar en el navegador**
   - Bienvenida: <http://localhost:8000/>
   - Documentación interactiva (Swagger): <http://localhost:8000/docs>
   - Alternativa Redoc: <http://localhost:8000/redoc>

---

## 🧱 Datos del recurso
**Tarea**
```json
{
  "id": 1,
  "titulo": "Comprar cuadernos",
  "descripcion": "Ir a la papelería"
}
```

---

## 🌐 Endpoints

### GET `/`
Mensaje de bienvenida (y enlace a `/docs`).

### GET `/tareas`
Lista todas las tareas.
- **Respuesta 200**: `List[Tarea]`

### GET `/tareas/{id}`
Obtiene una tarea específica por ID.
- **Respuesta 200**: `Tarea`
- **Errores**: `404` si no existe

### POST `/tareas`
Crea una nueva tarea.
- **Body**: `{"titulo": "str", "descripcion": "str (opcional)"}`
- **Respuesta 201**: `Tarea` (con `id` asignado)

### PUT `/tareas/{id}`
Actualiza parcial o totalmente una tarea.
- **Body**: `{"titulo": "str (opcional)", "descripcion": "str (opcional)"}`
- **Respuesta 200**: `Tarea` actualizada
- **Errores**: `404` si no existe

### DELETE `/tareas/{id}`
Elimina una tarea por ID.
- **Respuesta 204**: sin contenido
- **Errores**: `404` si no existe

---

## 🧪 Ejemplos con `curl`

> **Crear**
```bash
curl -X POST "http://localhost:8000/tareas" \
  -H "Content-Type: application/json" \
  -d "{\"titulo\":\"Estudiar FastAPI\",\"descripcion\":\"CRUD en memoria\"}"
```

> **Listar**
```bash
curl "http://localhost:8000/tareas"
```

> **Obtener por ID (ej. 1)**
```bash
curl "http://localhost:8000/tareas/1"
```

> **Actualizar (PUT)**
```bash
curl -X PUT "http://localhost:8000/tareas/1" \
  -H "Content-Type: application/json" \
  -d "{\"titulo\":\"Estudiar FastAPI (actualizado)\"}"
```

> **Eliminar**
```bash
curl -X DELETE "http://localhost:8000/tareas/1"
```

---

## ✅ Buenas prácticas aplicadas
- Validación con **Pydantic** (`min_length`, `max_length`, `Optional`).
- Códigos de estado coherentes (`201` al crear, `204` al eliminar, `404` en no encontrado).
- Documentación inline con **docstrings** y `response_model` para esquemas claros.
- Estructura simple y nombres en **español** (`/tareas`, `titulo`, `descripcion`).

> **Nota:** El almacenamiento es **en memoria**; si reinicias el servidor, se pierde la información (como pide el enunciado).

---

## 🧰 Postman / Thunder Client
- Importa la URL `http://localhost:8000/docs` (OpenAPI) en Postman para generar las requests automáticamente.
- O usa los ejemplos `curl` de arriba.

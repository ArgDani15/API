# API con FastAPI, Docker y PostgreSQL

## Descripción
Esta es una API sencilla creada con FastAPI, conectada a una base de datos PostgreSQL y ejecutada dentro de contenedores Docker.  
El proyecto permite probar endpoints básicos y validar el estado del servicio con "/health".

---

## Requisitos
- Docker Desktop
- Git

## Instalación y ejecución

>git clone https://github.com/ArgDani15/API

>cd API

>docker compose up --build

La API estará disponible en:  
http://localhost:8001/docs

## Pruebas rápidas

Activar venv (powershell)
>venv\Scripts\activate

Instalar dependencias
>pip install -r requirements.txt
>pip install pytest pytest-asyncio

>python -m pytest -v

### Verificar estado

curl -i http://localhost:8001/health

### Crear un ítem

curl -i -X POST http://localhost:8001/items   -H "Content-Type: application/json"   -d '{"nombre":"Camisa","descripcion":"Algodón","precio":19.99}'

### Obtener ítem por ID

curl -i http://localhost:8001/items/1

## Detener y limpiar
docker compose down -v

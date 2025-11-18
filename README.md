# API CRUD de Ventas de Autos

## Requisitos
- Python >= 3.8
- PostgreSQL
- Entorno virtual

## Instalación
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate     # Windows

pip install -r requirements.txt
echo DATABASE_URL=postgresql://user:password@localhost:5432/autos_db > .env

# Crear base de datos en PostgreSQL: `CREATE DATABASE autos_db;`

uvicorn main:app --reload
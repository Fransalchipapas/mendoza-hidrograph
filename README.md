## CREAMOS EL PROYECTO
```bash
mkdir hidrograph
cd hidrograph
uv init
uv venv
.venv\Scripts\activate
```
## DEPENDENCIAS
```bash
uv add django 
uv add djangorestframework ->API
uv add psycopg2-binary ->POSTGRE SQL
uv add python-dotenv ->VARIABLES 
uv add gunicorn -> PRODUCCION
uv add whitenoise 
uv add networkx -> GRAFOS
uv add geopandas -> GIS
uv add shapely
uv add pyproj
```

## Creamos el proyecto django
```bash
django-admin startproject config .
python manage.py startapp hidrologia  -> creamos la app
```
## Creamos el dokerfile y el compose.yml
## Construimos la compose build
```bash
docker compose build -> costruimos
docker compose up  -> levantamos
```
## Render

Servicio web con Docker, contexto en la raíz del repo, más una base PostgreSQL.

Variables:

- `SECRET_KEY`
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
## Subimos a Github
```text
    git init
    git add . 
    git commit -m "primer commit"
    creamos el repo y copiamos el link .git
    git remote add origin https://............
    git remote -v (get , push) #comprombamos
    git branch -M main (a la altura donde tenemos el .venv, .gitingnore ...)
    git push -u origin main  (hacemos push directamente por primera vez) 
    
    guardamos los cambios: git add . -> git status -> git commit -m "borramos ...." -> git push 
```
## Modificaciones
Modificamos el toml con  requires-python = ">=3.12" 
Agregamos  "dj-database-url>=2.2.0" dentro de dependecies  ->toml

Servicio web con Docker, contexto en la raíz del repo, más una base PostgreSQL.

Variables:

- `SECRET_KEY`
## dependencias esperadas
Ahora que necesitamos las dependencias instalamos todo
```bash
uv add psycopg[binary]
```
Coprobamos 123 de setting con uv run python manage.py check
Creamos una clave aleatoria para render
```bash
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
# Enviroment variables
Recordar que debe cuadrar lo que hay en settings con lo que hay en render

# Django templates
creamos templates en la app django(hidrologia) con los html

# Geo pandas
Necesario para nuestro csv que tiene geometrias multistring
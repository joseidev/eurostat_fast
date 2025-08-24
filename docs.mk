

# Obtener valores de un dataset con parametros de la tabla dataset




# Script importar csv a tabla

## Ejecuta el comando y exporta en el host en vez de en el contenedor
docker compose run --rm -v "$PWD:/app" app python -m app.scripts.export_datasets_sql

Migrations:
To run migration in local (not docker) change in .env POSTGRES_HOST=db from db to localhost
```bash
$ alembic revision --autogenerate -m "Change done"
$ alembic upgrade head
```

## Tareas
REMEBER ACTIVATE / DEACTIVATE .ENV

- Crear base de datos sql.
- Añadir registros de los datasets que me interesen.
- Crear endpoint que devuelve metada de todos los códigos disponibles.
- Campos tabla:
code: 'tps00203'
last_update of data: 2025-06-12T23:00:00+0200
description: 'Total unemployment rate'
data_start: 2013
data_end: 2014
fixed_filtered_params: {'F': 'A', 'age':'Y15-74', 'unit': 'PCT_ACT', 'sex': 'T'}
query_params: ['geo': ['EU27_2020', 'EA20', 'BE', 'BG', 'CZ', 'DK', 'DE', 'EE', 'IE', 'EL', 'ES', 'FR', 'HR', 'IT', 'CY', 'LV', 'LT', 'LU', 'HU', 'MT', 'NL', 'AT', 'PL', 'PT', 'RO', 'SI', 'SK', 'FI', 'SE', 'IS', 'NO', 'CH', 'BA', 'ME', 'MK', 'RS', 'TR', 'AL', 'EA19', 'LI', 'UK']]


Crear endpoint que devuelve metadata de código específico


Proceso:
- Añado dataset a tabla
- Pruebo que endpoint soporte query query_params
- Respuesta query
description: "Lo que sea"
fixed_filtered_params: {'F': 'A', 'age':'Y15-74', 'unit': 'PCT_ACT', 'sex': 'T'}
values: [...]


### Endpoints
/datasets//metadata
/datasets//metadata/<dataset_code>
/datasets/data/<dataset_code>/?[queryparams]
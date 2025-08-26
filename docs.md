### Tareas

- Listar indices y seleccionar
- Revisar nombres campos modelos
- Añadir categorías?
- Script importar csv a tabla

### Exportar tabla a csv

- Ejecuta el comando y exporta en el host en vez de en el contenedor

```bash
$ docker compose run --rm -v "$PWD:/app" app python -m app.scripts.export_datasets_sql
```

### Ejecutar migraciones

To run migration in local (not docker) change in .env POSTGRES_HOST=db from db to localhost

```bash
$ alembic revision --autogenerate -m "Description of change done"
$ alembic upgrade head
```

### Notas

- Remember activate/deactivate virtual environment

### Endpoints

/datasets//metadata  
/datasets//metadata/<dataset_code>  
/datasets/data/<dataset_code>/?[queryparams]

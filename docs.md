### Tareas

- Listar indices y seleccionar
- Revisar nombres campos modelos
- Añadir categorías?
- Script importar csv a tabla

### Exportar tabla a csv

- Ejecuta el comando y exporta en el host en vez de en el contenedor

```bash
docker compose run --rm -v "$PWD:/app" app python -m app.scripts.export_datasets_sql
docker compose run --rm -v "$PWD:/app" app python -m app.scripts.export_parameter_values_sql
docker compose run --rm -v "$PWD:/app" app python -m app.scripts.export_parameters_sql
docker compose run --rm -v "$PWD:/app" app python -m app.scripts.export_all_sql
```

### Ejecutar migraciones en local

- Change .env POSTGRES_HOST=db to localhost
- Environment has to be running:
- Run $ make run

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

## Listado indices

| Bloque                      | Dataset                                                 | Qué mide                            | Uso / Relevancia                                                            |
| --------------------------- | ------------------------------------------------------- | ----------------------------------- | --------------------------------------------------------------------------- |
| Crecimiento económico       | teina010 – GDP, current prices                          | PIB nominal                         | Tamaño total de la economía, comparaciones de riqueza absoluta              |
|                             | teina011 – GDP, volumes                                 | PIB real                            | Crecimiento económico ajustado por inflación                                |
|                             | teina020/teina021 – Consumo de hogares (nominal y real) | Gasto de los hogares                | Parte más importante del PIB; refleja nivel de consumo y bienestar          |
|                             | teina075_r2 – Compensation of employees                 | Coste laboral por sector            | Indica cuánto reciben los trabajadores y distribución sectorial de ingresos |
| Precios e inflación         | ei_cphi_m / teicp000 – HICP                             | Inflación armonizada                | Mide pérdida de poder adquisitivo                                           |
|                             | Subíndices HICP (alimentos, energía, vivienda)          | Precios por categoría               | Muestra qué bienes impactan más el presupuesto familiar                     |
| Mercado laboral             | ei_lmhr_m – Unemployment rate (monthly)                 | Tasa de desempleo mensual           | Estado del mercado laboral y oportunidades de trabajo                       |
|                             | TPS00203 – Total unemployment rate                      | Tasa de desempleo trimestral/anual  | Tendencia estructural del empleo                                            |
| Tipos de interés            | teimf100 – Day-to-day money market rates                | Precio del dinero a corto plazo     | Influye en créditos, hipotecas y consumo                                    |
|                             | ei_mfir_m – Interest rates monthly                      | Tipos de interés a distintos plazos | Indicador de política monetaria y coste de financiación                     |
| Comercio internacional      | ei_eteu27_2020_m – Comercio internacional UE-27         | Exportaciones e importaciones       | Salud de la economía y dependencia externa                                  |
|                             | ei_etea_m – Comercio internacional zona euro            | Exportaciones e importaciones       | Balance comercial y estabilidad económica del euro                          |
| Bienestar / Calidad de vida | teina021 – Consumo de hogares en volumen                | Poder adquisitivo real              | Mide capacidad de consumo de los ciudadanos                                 |
|                             | teina075_r2 – Compensation of employees                 | Ingresos laborales                  | Relacionado con equidad y nivel de vida                                     |
|                             | ei_lmhr_m – Desempleo                                   | Seguridad laboral                   | Refleja estabilidad del empleo                                              |
|                             | ei_cphi_m / teicp000 – Inflación                        | Coste de vida                       | Impacto directo en el presupuesto familiar                                  |

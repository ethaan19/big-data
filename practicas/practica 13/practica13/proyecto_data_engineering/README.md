# Proyecto Data Engineering

Proyecto modular para ingesta, transformación y análisis de datos, estructurado con paquetes y subpaquetes siguiendo buenas prácticas de ingeniería de datos.

## ¿Cómo ejecutar el pipeline principal?

```shell
python scripts/run_pipeline.py
```

## Estructura

- `config/`: Configuración por entorno.
- `data/`: Datos locales, no subir a git.
- `src/`: Código fuente organizado en subpaquetes.
- `tests/`: Pruebas unitarias y de integración.
- `notebooks/`: Jupyter notebooks para exploración.
- `scripts/`: Scripts ejecutables y utilitarios.
- `sql/`: Scripts SQL.
- `orchestration/`: Workflows de orquestación (ej: Airflow).
- `infrastructure/`: Infraestructura como código (IaC, Docker).
- `docs/`: Documentación del proyecto.

## Requisitos

```shell
pip install -r requirements.txt
```
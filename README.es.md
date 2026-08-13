# Lista de tareas CLI en Python

Herramienta de línea de comandos construida únicamente con la biblioteca estándar de Python. Permite añadir, listar, eliminar, guardar y cargar tareas pendientes.

## Ejecutar la aplicación

```bash
python3 app.py
```

El menú admite tantas tareas como sean necesarias durante una misma sesión. La lista muestra posiciones numéricas desde 1 y puede guardarse en `todos.csv` para recuperarla en otra ejecución.

## Ejecutar las pruebas

```bash
python3 test.py
```

Las pruebas cubren altas, listado numerado, eliminación, validaciones, persistencia CSV —incluidos títulos con comas—, archivos ausentes y el flujo CLI completo.

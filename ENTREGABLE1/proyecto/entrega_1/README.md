# Entrega 1 — Florería (Documentación y Demo)

Este directorio contiene la entrega adaptada a una tienda de flores. Incluye documentación en Markdown, un visor interactivo y una pequeña aplicación demo de inventario/pedidos.

Contenido principal
- `codigo_2.py` — Visor interactivo que muestra la documentación y las estructuras de tablas (clientes, flores, pedidos).
- `codigo.py` — Versión simplificada del visor (menú básico).
- `floreria_app.py` — Aplicación demo: listar inventario, buscar, ver detalle y crear pedidos. Tiene modo interactivo y modo demo (`--demo`).
- `build_docs.py` — Script que concatena los archivos de documentación en `docs/COMPLETE_DOCUMENTATION.md` y genera HTML si está instalado `markdown`.
- `docs/` — Carpeta donde se coloca la documentación generada.

Cómo ejecutar (PowerShell)

- Ejecutar la app en modo demo (no interactivo):
```powershell
python "proyecto/entrega_1/floreria_app.py" --demo
```

- Ejecutar la app en modo interactivo:
```powershell
python "proyecto/entrega_1/floreria_app.py"
```

- Ejecutar el visor de documentación (interactivo):
```powershell
python "proyecto/entrega_1/codigo_2.py"
```

- Generar la documentación compilada (MD + HTML opcional):
```powershell
python "proyecto/entrega_1/build_docs.py"
```

Dependencias opcionales
- `markdown` — para generar HTML desde Markdown (instalación opcional):
```powershell
pip install markdown
```

Notas técnicas
- El inventario y pedidos son gestionados en memoria (sin persistencia). Si quieres persistencia simple puedo añadir guardado/lectura en JSON.
- Ya se verificó que los scripts compilan (`python -m compileall proyecto/entrega_1`).

Próximos pasos recomendados
1. Agregar persistencia (JSON) para guardar inventario y pedidos entre ejecuciones.
2. Añadir pruebas unitarias (`pytest`) para `FloreriaApp` (listar, buscar, crear pedido con validaciones).
3. Mejorar la salida en consola con `rich` o `tabulate` para tablas más legibles.
4. Crear un pequeño CI (GitHub Actions) que ejecute `python -m compileall` y `python build_docs.py`.

Si quieres que implemente alguno de estos pasos ahora, dime cuál y lo hago.

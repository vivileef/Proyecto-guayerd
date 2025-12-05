# Proyecto: Florería - Documentación y Demo

Pequeño proyecto educativo que incluye:
- Documentación en Markdown sobre la estructura de datos de una tienda de flores.
- Scripts Python que muestran la documentación en consola y una pequeña app demo de inventario/pedidos.

Archivos principales:
- `proyecto/entrega_1/codigo_2.py` — Visor interactivo con estructura de tablas.
- `proyecto/entrega_1/codigo.py` — Visor simplificado.
- `proyecto/entrega_1/floreria_app.py` — App demo: listar, buscar, crear pedido (modo `--demo`).
- `proyecto/entrega_1/build_docs.py` — Script para concatenar documentación y generar HTML opcional.

Cómo usar:

1) Ejecutar la demo de la app:
```powershell
python "proyecto/entrega_1/floreria_app.py" --demo
```

2) Ejecutar el visor interactivo:
```powershell
python "proyecto/entrega_1/codigo_2.py"
```

3) Generar la documentación compilada (MD y opcional HTML):
```powershell
python "proyecto/entrega_1/build_docs.py"
```

Requisitos opcionales:
- `markdown` para generar HTML desde MD (pip install markdown)

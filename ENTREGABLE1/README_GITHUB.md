# 🌸 Florería - Demo & Documentación

¡Bienvenido! Este repositorio contiene una pequeña demostración educativa de una tienda de flores: documentación, un visor interactivo y una app de consola para gestionar inventario y pedidos (todo en memoria).

## ✨ Lo más destacable
- Visor interactivo de documentación (`proyecto/entrega_1/codigo_2.py`) con estructura de tablas (Flores, Clientes, Pedidos).
- App demo (`proyecto/entrega_1/floreria_app.py`) que permite listar inventario, buscar flores, ver detalles y crear pedidos.
- Documentación compilada en `proyecto/entrega_1/docs/COMPLETE_DOCUMENTATION.md` y HTML.

## 🚀 Rápido - comandos útiles (PowerShell)

- Ejecutar demo automático (no interactivo):
```powershell
python "proyecto/entrega_1/floreria_app.py" --demo
```

- Ejecutar app en modo interactivo:
```powershell
python "proyecto/entrega_1/floreria_app.py"
```

- Ver la documentación desde la consola:
```powershell
python "proyecto/entrega_1/print_docs.py"
```

- Ejecutar el visor de documentación (menú):
```powershell
python "proyecto/entrega_1/codigo_2.py"
```

- Generar documentación compilada (MD + HTML opcional):
```powershell
python "proyecto/entrega_1/build_docs.py"
```

## 📁 Estructura importante

- `proyecto/entrega_1/` — scripts de la entrega (visor, app, build_docs, docs, README local).
- `dataset/` — archivos de referencia de la base de datos (documentación).

## 🧪 Qué hace la App
- Lista inventario con nombre, tipo, precio y stock.
- Búsqueda por nombre o tipo.
- Ver detalle de un ítem.
- Crear pedido: valida stock, descuenta unidades y devuelve total.

Todo esto se realiza en memoria (sin modificar archivos externos). Si quieres persistencia, puedo añadir guardado/lectura en JSON.

## ✅ Recomendaciones y siguientes pasos
- Agregar persistencia (JSON) para que el inventario sobreviva entre ejecuciones.
- Añadir tests con `pytest` para cobertura básica.
- Mejorar salida con `rich` o `tabulate` para tablas bonitas.


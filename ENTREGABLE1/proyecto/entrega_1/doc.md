ChatGPT dijo:

📘 Documentación – Demo genérica (asincrónica)

1. Tema, problema y solución

Este proyecto simula la gestión de un sistema a partir de datos sintéticos.
El objetivo es disponer de un escenario de práctica para trabajar con conceptos de análisis, visualización y modelado, sin depender de fuentes externas ni datos sensibles.

2. Dataset de referencia: fuente, definición, estructura, tipos y escala de medición

Fuente: datos generados con fines educativos.
Definición: base que representa una entidad genérica, compuesta por varias tablas relacionadas (catálogo, usuarios, operaciones, detalle).

Ejemplo de tablas:

**Productos (`productos.csv`)** — ~100 filas  
```markdown
📘 Documentación – Tienda de Flores (asincrónica)

1. Tema, problema y solución

Este proyecto documenta un prototipo para la gestión de una tienda de flores. El objetivo es ofrecer una interface de línea de comandos que permita consultar la documentación del catálogo, estructura de datos (sin leer los Excel), y ver ejemplos de operaciones básicas (inventario y pedidos) para fines educativos.

2. Dataset de referencia: fuente, definición, estructura, tipos y escala de medición

Fuente: datos de referencia generados para la floristería.
Definición: conjunto de tablas relacionadas que representan clientes, flores/arreglos, pedidos y detalle de pedidos.

Tablas de ejemplo:

- `clientes.xlsx` — Información de clientes (nombre, dirección, teléfono, email).
- `flores.xlsx` — Catálogo de flores y arreglos (nombre, tipo, precio, stock).
- `pedidos.xlsx` — Pedidos realizados por clientes (fecha, total, estado).
- `detalle_pedidos.xlsx` — Ítems de cada pedido (producto, cantidad, precio_unit).

3. Información, pasos, pseudocódigo y diagrama del programa (Sprint 1)

En esta versión, el programa sirve como visor interactivo de la documentación. El usuario selecciona secciones desde un menú en la terminal y el programa imprime la información solicitada.

Contenidos accesibles desde el menú:

- Tema, problema y solución
- Dataset de referencia (fuente y definición)
- Estructura por tabla (columnas, tipo y escala de medición)
- Pseudocódigo y diagrama simplificado
- Sugerencias y mejoras asistidas por IA
- Salir

Pasos

1) Cargar textos/documentación en memoria (archivos markdown)
2) Mostrar menú numérico al usuario
3) Imprimir la sección elegida
4) Permitir volver al menú principal hasta salir

Pseudocódigo (resumido)

INICIAR
   CARGAR_DOCUMENTACION
   MIENTRAS True:
      MOSTRAR_MENU
      LEER entrada
      SI entrada == salir: ROMPER
      MOSTRAR_SECCION(entrada)
   FIN
FIN

Diagrama de flujo: (se puede agregar un archivo mermaid o imagen en la carpeta `docs/`)

4. Sugerencias y mejoras aplicadas con IA asistida

- Separar la documentación en módulos por tema (clientes, flores, pedidos)
- Implementar validaciones de entrada y manejo de excepciones
- Añadir una vista de ejemplo del inventario que muestre cada columna con su tipo y escala

``` 




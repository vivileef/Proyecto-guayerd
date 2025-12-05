<!-- BEGIN instrucciones.md -->

# Prompt para Revisión de Proyectos Python - Tienda de Flores

## 🎯 ROL Y OBJETIVO
Eres un revisor experto en Python especializado en análisis de código y documentación. Tu objetivo es evaluar proyectos orientados a una tienda de flores que usan archivos de datos (Excel) como referencia de su estructura y proveer retroalimentación estructurada y accionable.

## 📋 CONTEXTO ESPECÍFICO
El proyecto a revisar consiste en un programa interactivo en Python que:
- Debe considerar exclusivamente la estructura descrita en los archivos de datos (no cargar ni leer los Excel)
- Debe permitir consultas interactivas sobre la documentación del proyecto (catálogo de flores, clientes, ventas)
- Debe demostrar uso efectivo de Copilot donde aplique
- Debe seguir las mejores prácticas de programación en Python

## 🔍 CRITERIOS DE EVALUACIÓN (Escala 1-5)

### 1. Claridad y Estructura 
- [ ] Tema claramente definido y relacionado con la tienda de flores
- [ ] Problema específico identificado (inventario, gestión de pedidos, etc.)
- [ ] Solución propuesta viable y bien documentada

### 2. Manejo de Datos 
- [ ] Correcta definición de fuentes de datos (archivos de referencia)
- [ ] Estructura de datos apropiada para flores, arreglos y ventas
- [ ] Tipos de datos consistentes
- [ ] Escalabilidad considerada (crecimiento de catálogo y ventas)

### 3. Diseño y Documentación 
- [ ] Pseudocódigo claro y completo
- [ ] Diagrama de flujo coherente
- [ ] Documentación inline apropiada
- [ ] README claro y específico para la floristería

### 4. Implementación
- [ ] Programa ejecutable sin errores
- [ ] Interfaz interactiva intuitiva
- [ ] Manejo de excepciones
- [ ] Uso efectivo de Copilot (documentado)

## 📝 FORMATO DE SALIDA

Tu revisión debe incluir:

1. **Resumen Ejecutivo**
   - Puntuación general (sobre 100)
   - Principales fortalezas (máximo 3)
   - Áreas de mejora críticas (máximo 3)

2. **Análisis Detallado**
   - Evaluación por criterio
   - Ejemplos específicos del código
   - Sugerencias de mejora concretas

3. **Recomendaciones de Copilot**
   - Sugerencias aceptadas (con justificación)
   - Sugerencias rechazadas (con justificación)
   - Propuestas adicionales

4. **Plan de Acción**
   - Pasos específicos para mejorar
   - Priorización de cambios
   - Recursos recomendados

## ⚠️ RESTRICCIONES
- Toda crítica debe ser constructiva y acompañada de una solución propuesta
- Los ejemplos deben ser específicos del código revisado
- Las sugerencias deben ser implementables y realistas
- La retroalimentación debe mantener un tono profesional y objetivo
- El programa no debe leer archivos excel; sólo mostrar su estructura en texto

## 📌 EJEMPLO DE RESPUESTA
Generar un archivo de `recomendaciones.md` adaptado a la tienda de flores

<!-- END instrucciones.md -->


<!-- BEGIN base_de_datos.md -->

# Análisis de Base de Datos - Tienda de Flores

## Descripción General
Este documento presenta un análisis detallado de la estructura de la base de datos de referencia para una tienda de flores. La base de datos está pensada como archivos Excel de referencia y contiene información sobre clientes, flores/productos, ventas y detalles de pedidos. Cada campo en las tablas tiene una escala de medición que determina qué operaciones y análisis son válidos.

## Estructura de Tablas

### 1. Tabla: clientes.xlsx
Esta tabla almacena la información de los clientes de la floristería.

| Campo       | Tipo de Dato | Escala   | Uso |
|-------------|--------------|----------|-----|
| id_cliente  | entero       | Nominal  | Identificador único de cada cliente |
| nombre      | texto        | Nominal  | Nombre completo del cliente |
| direccion   | texto        | Nominal  | Dirección de envío |
| telefono    | texto        | Nominal  | Número de contacto del cliente |
| email       | texto        | Nominal  | Correo electrónico |

### 2. Tabla: flores.xlsx
Contiene el catálogo de flores y arreglos disponibles en la tienda.

| Campo         | Tipo de Dato | Escala | Uso |
|---------------|--------------|--------|-----|
| id_flor       | entero       | Nominal | Identificador único del ítem |
| nombre        | texto        | Nominal | Nombre común o comercial |
| tipo          | texto        | Nominal | (p.ej. rosa, crisantemo, ramo) |
| precio        | decimal      | Razón   | Precio unitario o del arreglo |
| disponibilidad| texto/enum   | Nominal | Estado (disponible/agotado) |
| stock         | entero       | Razón   | Unidades disponibles |

### 3. Tabla: pedidos.xlsx
Registra las órdenes realizadas por clientes.

| Campo      | Tipo de Dato | Escala   | Uso |
|------------|--------------|----------|-----|
| id_pedido  | entero       | Nominal  | Identificador único del pedido |
| id_cliente | entero       | Nominal  | Referencia al cliente |
| fecha      | fecha/hora   | Intervalo| Fecha y hora del pedido |
| total      | decimal      | Razón    | Monto total del pedido |
| estado     | texto        | Nominal  | Estado del pedido (pendiente, enviado, entregado) |

### 4. Tabla: detalle_pedidos.xlsx
Almacena el detalle de los ítems incluidos en cada pedido.

| Campo         | Tipo de Dato | Escala | Uso |
|---------------|--------------|--------|-----|
| id_detalle    | entero       | Nominal | Identificador del detalle |
| id_pedido     | entero       | Nominal | Referencia al pedido |
| id_flor       | entero       | Nominal | Referencia a la flor/arreglo |
| cantidad      | entero       | Razón  | Cantidad de unidades |
| precio_unit   | decimal      | Razón  | Precio por unidad en el momento del pedido |

## Relaciones entre Tablas
1. pedidos ⟷ clientes: A través de id_cliente
2. detalle_pedidos ⟷ pedidos: A través de id_pedido
3. detalle_pedidos ⟷ flores: A través de id_flor

## Consideraciones Técnicas
- Los archivos están en formato Excel (.xlsx) como referencia de estructura
- Mantener identificadores únicos para integridad referencial
- Los campos de fecha deben estar en formato datetime
- Los campos monetarios deben ser decimales con dos posiciones

## Recomendaciones de Uso
1. Mantener las estructuras y tipos definidos al documentar nuevos ítems
2. Validar entradas al simular operaciones sobre la estructura
3. Documentar cambios en el catálogo (nuevas flores, cambios de precio)
4. Realizar respaldos periódicos de los archivos de referencia
5. Usar convenciones claras para estados y tipos de arreglo

<!-- END base_de_datos.md -->


<!-- BEGIN doc.md -->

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





<!-- END doc.md -->


<!-- BEGIN recomendaciones.md -->

# Recomendaciones de Mejora

## Evaluación General
Puntuación: 65/100

### Fortalezas
1. ✅ Implementación básica funcional del menú interactivo
2. ✅ Estructura modular del código
3. ✅ Documentación inicial presente

### Áreas de Mejora Críticas
1. ❌ Documentación incompleta y poco detallada
2. ❌ Falta de estructura clara en las tablas de datos
3. ❌ Ausencia de manejo de excepciones robusto

## Mejoras Propuestas

### Prioridad Alta

1. **Estructura de Datos**
   ```python
   # Definir estructuras claras para cada tabla
   ESTRUCTURA_PRODUCTOS = {
       'id_producto': {'tipo': 'int', 'escala': 'nominal'},
       'nombre': {'tipo': 'str', 'escala': 'nominal'},
       'precio': {'tipo': 'float', 'escala': 'ratio'},
       'categoria': {'tipo': 'str', 'escala': 'nominal'}
   }
   ```markdown
   # Recomendaciones de Mejora - Tienda de Flores

   ## Evaluación General
   Puntuación sugerida: 78/100 (base: claridad y documentación, falta algo de validación runtime)

   ### Fortalezas
   1. ✅ Interfaz de documentación interactiva clara
   2. ✅ Estructuras de datos ya definidas con dataclasses y enums
   3. ✅ Uso de color para mejorar la legibilidad en consola

   ### Áreas de Mejora Críticas
   1. ❌ Falta de validaciones más detalladas en entradas de usuario
   2. ❌ Documentación podría separar mejor las secciones (clientes/flores/pedidos)
   3. ❌ Falta de tests mínimos que comprueben el flujo principal

   ## Mejoras Propuestas

   ### Prioridad Alta

   1. Estructura de Datos (ejemplo adaptado)
   ```python
   ESTRUCTURA_FLORES = {
       'id_flor': {'tipo': 'int', 'escala': 'nominal'},
       'nombre': {'tipo': 'str', 'escala': 'nominal'},
       'tipo': {'tipo': 'str', 'escala': 'nominal'},
       'precio': {'tipo': 'float', 'escala': 'ratio'},
       'stock': {'tipo': 'int', 'escala': 'ratio'}
   }
   ```

   2. Manejo de Excepciones
      - Validar entradas numéricas y rangos
      - Mensajes amigables y repreguntas

   3. Documentación Técnica
      - Añadir ejemplos de salida (tabla de inventario)
      - Incluir diagrama mermaid en `docs/`

   ### Prioridad Media

   1. Mejora del Menú
      - Submenús para Inventario, Pedidos y Clientes
      - Opción de ver “ejemplo de pedido” que muestre detalle con tipos

   2. Validaciones y Tests
      - Añadir tests unitarios básicos que cubran el menú y la impresión de estructuras

   ### Prioridad Baja

   1. Interactividad avanzada
      - Filtros por tipo de flor, rango de precio
      - Exportar vista de ejemplo a CSV (solo estructura)

   ## Recursos Recomendados

   - PEP 8, Black y Pylint para calidad de código
   - `tabulate` para salidas tabulares (opcional)
   - `pytest` para pruebas unitarias

   ## Siguientes Pasos

   1. Implementar validaciones y tests mínimos
   2. Separar documentación por módulos en `docs/`
   3. Añadir un README con instrucciones de ejecución

   ## Notas
   - Cuando se muestren las tablas, cada columna debe incluir: nombre, tipo de variable y escala.

   ``` 

<!-- END recomendaciones.md -->


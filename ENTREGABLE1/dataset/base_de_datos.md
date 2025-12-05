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
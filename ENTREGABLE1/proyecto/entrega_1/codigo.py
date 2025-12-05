"""floreria_doc.py
Visor simple de documentación para una tienda de flores.
"""

def imprimir_seccion(op):
    if op == 1:
        print("""
## 1. Tema, problema y solución
Proyecto: Gestión documental para una tienda de flores.
Problema: Necesidad de tener una referencia clara del catálogo, clientes y pedidos sin depender de la lectura directa de archivos.
Solución: Visor interactivo que muestra la estructura de las tablas y ejemplos de uso.
""")

    elif op == 2:
        print("""
## 2. Dataset de referencia
Fuente: Datos de referencia para la floristería.
Tablas: clientes.xlsx, flores.xlsx, pedidos.xlsx, detalle_pedidos.xlsx
Cada tabla documenta las columnas, tipos y escalas de medición.
""")

    elif op == 3:
        print("""
## 3. Pasos y pseudocódigo
1) Cargar documentación en memoria (archivos md)
2) Mostrar menú
3) Mostrar la sección solicitada
4) Repetir hasta salir
""")

    elif op == 4:
        print("""
## 4. Sugerencias y mejoras
- Separar documentación por módulos (clientes, flores, pedidos)
- Añadir validaciones de entrada
- Implementar tests básicos
""")

    else:
        print("Opción inválida.")


def mostrar_menu():
    while True:
        print("\n=== Menú Tienda de Flores ===")
        print("1) Tema, problema y solución")
        print("2) Dataset de referencia")
        print("3) Pasos y pseudocódigo")
        print("4) Sugerencias y mejoras")
        print("0) Salir")
        try:
            op = int(input("Elegí una opción: "))
        except ValueError:
            print("Entrada inválida. Intenta nuevamente.")
            continue
        if op == 0:
            print("Fin.")
            break
        imprimir_seccion(op)


if __name__ == "__main__":
    mostrar_menu()


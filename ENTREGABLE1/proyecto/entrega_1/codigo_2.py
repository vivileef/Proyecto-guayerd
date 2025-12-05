"""Florería - Sistema de Documentación Interactiva
Este programa muestra la documentación y estructura de datos de ejemplo
para una tienda de flores (sin leer archivos Excel, sólo mostrando la estructura).

Autor: Evelyn
Fecha: Octubre 2025
"""

from typing import Dict
from dataclasses import dataclass
from enum import Enum
import sys
try:
    from colorama import init, Fore, Style
    init()
except Exception:
    # colorama es opcional; definir placeholders
    class Fore:
        CYAN = ''
        GREEN = ''
        YELLOW = ''
        RED = ''
    class Style:
        RESET_ALL = ''


class EscalaMedicion(Enum):
    NOMINAL = "nominal"
    ORDINAL = "ordinal"
    INTERVALO = "intervalo"
    RATIO = "ratio"


@dataclass
class CampoTabla:
    tipo: str
    escala: EscalaMedicion
    descripcion: str = ""


# Estructuras adaptadas a tienda de flores
ESTRUCTURA_FLORES = {
    'id_flor': CampoTabla('int', EscalaMedicion.NOMINAL, 'Identificador único del ítem'),
    'nombre': CampoTabla('str', EscalaMedicion.NOMINAL, 'Nombre de la flor o arreglo'),
    'tipo': CampoTabla('str', EscalaMedicion.NOMINAL, 'Tipo (p.ej. rosa, ramo, planta)'),
    'precio': CampoTabla('float', EscalaMedicion.RATIO, 'Precio unitario o del arreglo'),
    'stock': CampoTabla('int', EscalaMedicion.RATIO, 'Unidades disponibles')
}

ESTRUCTURA_CLIENTES = {
    'id_cliente': CampoTabla('int', EscalaMedicion.NOMINAL, 'Identificador único del cliente'),
    'nombre': CampoTabla('str', EscalaMedicion.NOMINAL, 'Nombre completo del cliente'),
    'direccion': CampoTabla('str', EscalaMedicion.NOMINAL, 'Dirección de envío'),
    'telefono': CampoTabla('str', EscalaMedicion.NOMINAL, 'Teléfono de contacto'),
    'email': CampoTabla('str', EscalaMedicion.NOMINAL, 'Correo electrónico')
}

ESTRUCTURA_PEDIDOS = {
    'id_pedido': CampoTabla('int', EscalaMedicion.NOMINAL, 'Identificador único del pedido'),
    'id_cliente': CampoTabla('int', EscalaMedicion.NOMINAL, 'Referencia al cliente'),
    'fecha': CampoTabla('datetime', EscalaMedicion.INTERVALO, 'Fecha y hora del pedido'),
    'total': CampoTabla('float', EscalaMedicion.RATIO, 'Monto total del pedido'),
    'estado': CampoTabla('str', EscalaMedicion.NOMINAL, 'Estado (pendiente/enviado/entregado)')
}


class DocumentacionFloreria:
    @staticmethod
    def tema_problema_solucion() -> str:
        return f"""{Fore.CYAN}
## 1. Tema, problema y solución{Style.RESET_ALL}

{Fore.GREEN}Tema:{Style.RESET_ALL} Sistema de documentación para una tienda de flores

{Fore.GREEN}Problema:{Style.RESET_ALL}
- Necesidad de una referencia clara del catálogo y procesos sin cargar archivos de datos

{Fore.GREEN}Solución:{Style.RESET_ALL}
- Visor interactivo que muestra estructuras, ejemplos y sugerencias de mejora
"""

    @staticmethod
    def dataset_referencia() -> str:
        return f"""{Fore.CYAN}
## 2. Dataset de Referencia{Style.RESET_ALL}

{Fore.GREEN}Fuente:{Style.RESET_ALL} Datos de referencia generados para la floristería
{Fore.GREEN}Definición:{Style.RESET_ALL} Tablas: clientes.xlsx, flores.xlsx, pedidos.xlsx, detalle_pedidos.xlsx
"""

    @staticmethod
    def mostrar_estructura_tabla(nombre: str, estructura: Dict[str, CampoTabla]) -> str:
        resultado = f"\n{Fore.YELLOW}Estructura de {nombre}:{Style.RESET_ALL}\n"
        resultado += f"\n{'Campo':<15} {'Tipo':<12} {'Escala':<10} {'Descripción':<30}\n"
        resultado += "-" * 70 + "\n"
        for campo, info in estructura.items():
            escala = info.escala.value if isinstance(info.escala, EscalaMedicion) else str(info.escala)
            resultado += f"{campo:<15} {info.tipo:<12} {escala:<10} {info.descripcion:<30}\n"
        return resultado

    @staticmethod
    def informacion_tecnica() -> str:
        return f"""{Fore.CYAN}
## 3. Información Técnica{Style.RESET_ALL}

Pseudocódigo:
1. Iniciar
2. Mostrar menú
3. Mostrar sección seleccionada
4. Salir
"""

    @staticmethod
    def ayuda_copilot() -> str:
        return f"""{Fore.CYAN}
## 4. Uso de Copilot{Style.RESET_ALL}

Mejoras sugeridas por Copilot:
- Separar estructuras en módulos
- Añadir validaciones y tests
"""


class MenuFloreria:
    def __init__(self):
        self.doc = DocumentacionFloreria()
        self.opciones = {
            1: ("Tema, Problema y Solución", self.doc.tema_problema_solucion),
            2: ("Dataset de Referencia", self.doc.dataset_referencia),
            3: ("Estructura Flores", lambda: self.doc.mostrar_estructura_tabla("Flores", ESTRUCTURA_FLORES)),
            4: ("Estructura Clientes", lambda: self.doc.mostrar_estructura_tabla("Clientes", ESTRUCTURA_CLIENTES)),
            5: ("Estructura Pedidos", lambda: self.doc.mostrar_estructura_tabla("Pedidos", ESTRUCTURA_PEDIDOS)),
            6: ("Información Técnica", self.doc.informacion_tecnica),
            7: ("Ayuda y Copilot", self.doc.ayuda_copilot)
        }

    def mostrar_menu(self) -> None:
        print()
        print("=== Menú Principal - Florería ===")
        for num, (nombre, _) in self.opciones.items():
            print(f"{num}) {nombre}")
        print("0) Salir")

    def ejecutar(self) -> None:
        while True:
            try:
                self.mostrar_menu()
                opcion = input(f"\n{Fore.GREEN}Seleccione una opción: {Style.RESET_ALL}")
                if opcion == "0":
                    print(f"\n{Fore.YELLOW}¡Gracias por usar la documentación de la florería!{Style.RESET_ALL}")
                    break
                opcion = int(opcion)
                if opcion in self.opciones:
                    print(self.opciones[opcion][1]())
                else:
                    print(f"{Fore.RED}Opción no válida{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED}Por favor ingrese un número válido{Style.RESET_ALL}")
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Programa terminado por el usuario{Style.RESET_ALL}")
                sys.exit(0)
            except Exception as e:
                print(f"{Fore.RED}Error inesperado: {str(e)}{Style.RESET_ALL}")


def main():
    try:
        # Mostrar bienvenida simple en consola
        print("Bienvenido a la Florería - Documentación interactiva\n")
        menu = MenuFloreria()
        menu.ejecutar()
    except Exception as e:
        print(f"{Fore.RED}Error crítico: {str(e)}{Style.RESET_ALL}")
        sys.exit(1)


if __name__ == "__main__":
    main()
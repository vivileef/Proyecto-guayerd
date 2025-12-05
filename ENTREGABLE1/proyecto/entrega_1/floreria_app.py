"""floreria_app.py
Aplicación simple en consola para una tienda de flores.
Funciones:
- Mostrar inventario
- Buscar flores por nombre o tipo
- Ver detalle de una flor
- Crear pedido simple (en memoria)

Incluye una opción --demo para ejecutar un flujo de ejemplo no interactivo.
"""

from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
import sys

@dataclass
class Flor:
    id_flor: int
    nombre: str
    tipo: str
    precio: float
    stock: int

@dataclass
class Cliente:
    id_cliente: int
    nombre: str
    direccion: str
    telefono: str
    email: str

@dataclass
class PedidoItem:
    id_flor: int
    nombre: str
    cantidad: int
    precio_unit: float

@dataclass
class Pedido:
    id_pedido: int
    id_cliente: int
    items: List[PedidoItem]
    total: float
    estado: str = "pendiente"


class FloreriaApp:
    def __init__(self):
        self.flores: Dict[int, Flor] = {}
        self.clientes: Dict[int, Cliente] = {}
        self.pedidos: Dict[int, Pedido] = {}
        self.next_pedido = 1
        self._seed_data()

    def _seed_data(self):
        # Datos sintéticos para demo
        catalogo = [
            Flor(1, "Rosa Roja", "rosa", 3.5, 50),
            Flor(2, "Ramo Primavera", "ramo", 25.0, 10),
            Flor(3, "Lirio Blanco", "lirio", 4.0, 20),
            Flor(4, "Tulipán Amarillo", "tulipan", 2.5, 15),
        ]
        for f in catalogo:
            self.flores[f.id_flor] = f

        self.clientes[1] = Cliente(1, "Cliente Demo", "Calle Falsa 123", "12345678", "demo@example.com")

    def listar_inventario(self) -> str:
        lines = ["ID | Nombre               | Tipo     | Precio | Stock", "---------------------------------------------"]
        for f in self.flores.values():
            lines.append(f"{f.id_flor:2d} | {f.nombre:20s} | {f.tipo:8s} | ${f.precio:6.2f} | {f.stock:5d}")
        return "\n".join(lines)

    def buscar(self, q: str) -> List[Flor]:
        ql = q.lower()
        return [f for f in self.flores.values() if ql in f.nombre.lower() or ql in f.tipo.lower()]

    def detalle(self, id_flor: int) -> Optional[Flor]:
        return self.flores.get(id_flor)

    def crear_pedido(self, id_cliente: int, items: List[Dict]) -> Pedido:
        pedido_items: List[PedidoItem] = []
        total = 0.0
        # Validar stock y crear items
        for it in items:
            f = self.flores.get(it['id_flor'])
            if not f:
                raise ValueError(f"Flor id {it['id_flor']} no existe")
            if it['cantidad'] <= 0:
                raise ValueError("La cantidad debe ser positiva")
            if it['cantidad'] > f.stock:
                raise ValueError(f"Stock insuficiente para {f.nombre}")
            pedido_items.append(PedidoItem(f.id_flor, f.nombre, it['cantidad'], f.precio))
            total += f.precio * it['cantidad']

        # descontar stock
        for it in pedido_items:
            self.flores[it.id_flor].stock -= it.cantidad

        pedido = Pedido(self.next_pedido, id_cliente, pedido_items, round(total, 2))
        self.pedidos[self.next_pedido] = pedido
        self.next_pedido += 1
        return pedido


def run_interactive(app: FloreriaApp):
    print("Bienvenido a la Florería - App interactiva (demo)")
    while True:
        print("\nMenú:\n1) Ver inventario\n2) Buscar flor\n3) Ver detalle\n4) Crear pedido\n0) Salir")
        try:
            op = int(input("Opción: "))
        except ValueError:
            print("Entrada inválida")
            continue
        if op == 0:
            print("Saliendo.")
            break
        elif op == 1:
            print(app.listar_inventario())
        elif op == 2:
            q = input("Ingrese nombre o tipo: ")
            resultados = app.buscar(q)
            if not resultados:
                print("No se encontraron flores.")
            else:
                for f in resultados:
                    print(f"{f.id_flor} - {f.nombre} ({f.tipo}) - ${f.precio} - stock: {f.stock}")
        elif op == 3:
            try:
                idf = int(input("ID de la flor: "))
            except ValueError:
                print("ID inválido")
                continue
            f = app.detalle(idf)
            if not f:
                print("Flor no encontrada")
            else:
                print(asdict(f))
        elif op == 4:
            try:
                idc = int(input("ID cliente (ej:1): "))
            except ValueError:
                print("ID cliente inválido")
                continue
            items = []
            while True:
                try:
                    idf = int(input("ID flor (0 para terminar): "))
                except ValueError:
                    print("ID inválido")
                    continue
                if idf == 0:
                    break
                try:
                    cant = int(input("Cantidad: "))
                except ValueError:
                    print("Cantidad inválida")
                    continue
                items.append({'id_flor': idf, 'cantidad': cant})
            try:
                pedido = app.crear_pedido(idc, items)
                print(f"Pedido creado: {pedido.id_pedido} - total: ${pedido.total}")
            except Exception as e:
                print(f"Error creando pedido: {e}")
        else:
            print("Opción no válida")


def run_demo():
    app = FloreriaApp()
    print("-- Demo: listar inventario --")
    print(app.listar_inventario())
    print("\n-- Demo: buscar 'rosa' --")
    for f in app.buscar('rosa'):
        print(f"{f.id_flor} - {f.nombre} - ${f.precio}")
    print("\n-- Demo: crear pedido válido --")
    pedido = app.crear_pedido(1, [{'id_flor': 1, 'cantidad': 2}, {'id_flor': 3, 'cantidad': 1}])
    print(f"Pedido creado: {pedido.id_pedido} - total: ${pedido.total}")
    print("\n-- Demo: listar inventario tras pedido --")
    print(app.listar_inventario())


if __name__ == '__main__':
    if '--demo' in sys.argv:
        run_demo()
    else:
        run_interactive(FloreriaApp())

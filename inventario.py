# inventario.py

class Inventario:
    def __init__(self):
        self.productos = {}

    def registrar_producto(self, id, nombre, cantidad):
        self.productos[id] = {
            "nombre": nombre,
            "cantidad": cantidad
        }

    def consultar_producto(self, id):
        return self.productos[id]
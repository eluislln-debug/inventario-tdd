# inventario.py

class Inventario:
    def __init__(self):
        self.productos = {}

    def registrar_producto(self, id, nombre, cantidad):
        if id in self.productos:
            raise ValueError("Producto ya existe")
        self.productos[id] = {
            "nombre": nombre,
            "cantidad": cantidad
        }

    def consultar_producto(self, id):
        return self.productos[id]
    
    def actualizar_cantidad(self, id, nueva_cantidad):
        if id not in self.productos:
            raise ValueError("Producto no encontrado")
        self.productos[id]["cantidad"] = nueva_cantidad
    
    def consultar_producto(self, id):
        if id not in self.productos:
            raise ValueError("Producto no encontrado")
        return self.productos[id]
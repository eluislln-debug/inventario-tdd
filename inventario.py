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
    
    def _verificar_existencia(self, id):
        if id not in self.productos:
            raise ValueError("Producto no encontrado")

    def consultar_producto(self, id):
        self._verificar_existencia(id)
        return self.productos[id]

    def actualizar_cantidad(self, id, nueva_cantidad):
        self._verificar_existencia(id)
        self.productos[id]["cantidad"] = nueva_cantidad
    
    def listar_productos(self):
        return [
            {"id": id, **datos}
            for id, datos in self.productos.items()
        ]
    
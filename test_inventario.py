# test_inventario.py

from inventario import Inventario

def test_registrar_producto():
    inventario = Inventario()
    inventario.registrar_producto("1", "Laptop", 10)

    producto = inventario.consultar_producto("1")
    assert producto["nombre"] == "Laptop"
    assert producto["cantidad"] == 10
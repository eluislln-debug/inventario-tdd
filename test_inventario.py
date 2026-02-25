# test_inventario.py
import pytest
from inventario import Inventario

def test_registrar_producto():
    inventario = Inventario()
    inventario.registrar_producto("1", "Laptop", 10)

    producto = inventario.consultar_producto("1")
    assert producto["nombre"] == "Laptop"
    assert producto["cantidad"] == 10

def test_actualizar_cantidad():
    inventario = Inventario()
    inventario.registrar_producto("1", "Laptop", 10)

    inventario.actualizar_cantidad("1", 20)
    producto = inventario.consultar_producto("1")

    assert producto["cantidad"] == 20

def test_consultar_producto_inexistente():
    inventario = Inventario()

    with pytest.raises(ValueError):
        inventario.consultar_producto("1")

def test_listar_productos():
    inventario = Inventario()
    inventario.registrar_producto("1", "Laptop", 10)
    inventario.registrar_producto("2", "Mouse", 5)

    productos = inventario.listar_productos()

    assert len(productos) == 2
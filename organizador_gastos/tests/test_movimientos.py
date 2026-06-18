import pytest
import os
import sys

# Agregar el directorio raíz al path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models.movimiento import Movimiento
from app.models.gestor_gastos import GestorGastos

def test_crear_movimiento_ingreso_valido():
    """Prueba válida 1: Crear un movimiento de ingreso correctamente."""
    mov = Movimiento("ingreso", 1500.50, "Salario", "Pago quincenal")
    assert mov.tipo == "ingreso"
    assert mov.monto == 1500.50
    assert mov.categoria == "Salario"
    assert mov.descripcion == "Pago quincenal"
    assert mov.fecha is not None

def test_gestor_calcula_balance_correctamente():
    """Prueba válida 2: Verificar que el gestor calcula bien el balance."""
    # Usar un archivo de prueba para no afectar datos reales
    gestor = GestorGastos(archivo_datos="data/test_datos.json")
    gestor.movimientos = [] # Limpiar por si acaso
    
    # Agregar movimientos
    gestor.agregar_movimiento(Movimiento("ingreso", 2000, "Salario", "Sueldo"))
    gestor.agregar_movimiento(Movimiento("gasto", 500, "Alquiler", "Pago renta"))
    gestor.agregar_movimiento(Movimiento("gasto", 300, "Comida", "Supermercado"))
    
    resumen = gestor.obtener_resumen()
    
    assert resumen["ingresos"] == 2000
    assert resumen["gastos"] == 800
    assert resumen["balance"] == 1200
    
    # Limpiar archivo de prueba
    if os.path.exists("data/test_datos.json"):
        os.remove("data/test_datos.json")

def test_movimiento_monto_invalido():
    """Prueba inválida 1: Intentar crear un movimiento con monto negativo o cero."""
    with pytest.raises(ValueError, match="El monto debe ser mayor a cero"):
        Movimiento("gasto", -50, "Transporte", "Taxi")
        
    with pytest.raises(ValueError, match="El monto debe ser mayor a cero"):
        Movimiento("ingreso", 0, "Regalo", "Nada")

def test_movimiento_tipo_invalido():
    """Prueba inválida 2: Intentar crear un movimiento con un tipo no permitido."""
    with pytest.raises(ValueError, match="El tipo debe ser 'ingreso' o 'gasto'"):
        Movimiento("prestamo", 1000, "Deuda", "Prestamo al banco")

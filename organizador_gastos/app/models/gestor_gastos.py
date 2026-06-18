import pandas as pd
import json
import os
from .movimiento import Movimiento

class GestorGastos:
    """
    Gestiona la colección de movimientos y realiza operaciones sobre ellos.
    """

    def __init__(self, archivo_datos: str = "data/movimientos.json"):
        self.movimientos = []
        self.archivo_datos = archivo_datos
        self.cargar_datos()

    def agregar_movimiento(self, movimiento: Movimiento):
        """Agrega un nuevo movimiento y guarda los datos."""
        self.movimientos.append(movimiento)
        self.guardar_datos()

    def eliminar_movimiento(self, indice: int):
        """Elimina un movimiento por su índice."""
        if 0 <= indice < len(self.movimientos):
            del self.movimientos[indice]
            self.guardar_datos()
            return True
        return False

    def obtener_resumen(self):
        """Calcula el total de ingresos, gastos y el balance actual."""
        ingresos = sum(m.monto for m in self.movimientos if m.tipo == "ingreso")
        gastos = sum(m.monto for m in self.movimientos if m.tipo == "gasto")
        balance = ingresos - gastos
        return {"ingresos": ingresos, "gastos": gastos, "balance": balance}

    def obtener_estadisticas_categorias(self):
        """Devuelve un resumen de gastos por categoría."""
        gastos = [m for m in self.movimientos if m.tipo == "gasto"]
        if not gastos:
            return {}
        
        df = pd.DataFrame([m.to_dict() for m in gastos])
        resumen = df.groupby("categoria")["monto"].sum().to_dict()
        return resumen

    def guardar_datos(self):
        """Guarda los movimientos en un archivo JSON."""
        # Asegurar que el directorio existe
        os.makedirs(os.path.dirname(self.archivo_datos), exist_ok=True)
        
        datos = [m.to_dict() for m in self.movimientos]
        with open(self.archivo_datos, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)

    def cargar_datos(self):
        """Carga los movimientos desde un archivo JSON."""
        if os.path.exists(self.archivo_datos):
            try:
                with open(self.archivo_datos, 'r', encoding='utf-8') as f:
                    datos = json.load(f)
                    self.movimientos = [Movimiento.from_dict(d) for d in datos]
            except (json.JSONDecodeError, KeyError):
                self.movimientos = []

    def exportar_csv(self, ruta_archivo: str = "data/reporte_movimientos.csv"):
        """Exporta todos los movimientos a un archivo CSV."""
        if not self.movimientos:
            return False
            
        os.makedirs(os.path.dirname(ruta_archivo), exist_ok=True)
        df = pd.DataFrame([m.to_dict() for m in self.movimientos])
        df.to_csv(ruta_archivo, index=False, encoding='utf-8')
        return True

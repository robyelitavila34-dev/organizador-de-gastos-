from datetime import datetime

class Movimiento:
    """
    Representa un movimiento financiero (ingreso o gasto).
    """

    def __init__(self, tipo: str, monto: float, categoria: str, descripcion: str, fecha: str = None):
        if tipo not in ["ingreso", "gasto"]:
            raise ValueError("El tipo debe ser 'ingreso' o 'gasto'")
        if monto <= 0:
            raise ValueError("El monto debe ser mayor a cero")

        self.tipo = tipo
        self.monto = monto
        self.categoria = categoria
        self.descripcion = descripcion
        self.fecha = fecha if fecha else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        """Convierte el movimiento a un diccionario para facilitar su almacenamiento."""
        return {
            "tipo": self.tipo,
            "monto": self.monto,
            "categoria": self.categoria,
            "descripcion": self.descripcion,
            "fecha": self.fecha
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Crea un movimiento a partir de un diccionario."""
        return cls(
            tipo=data["tipo"],
            monto=data["monto"],
            categoria=data["categoria"],
            descripcion=data["descripcion"],
            fecha=data.get("fecha")
        )

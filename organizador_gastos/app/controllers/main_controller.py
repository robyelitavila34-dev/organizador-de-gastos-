from app.models.movimiento import Movimiento
from app.models.gestor_gastos import GestorGastos
from app.views.consola_view import ConsolaView

class MainController:
    """
    Conecta el modelo (GestorGastos) con la vista (ConsolaView).
    """

    def __init__(self):
        self.modelo = GestorGastos()
        self.vista = ConsolaView()

    def iniciar(self):
        """Inicia el bucle principal de la aplicación."""
        while True:
            opcion = self.vista.mostrar_menu()

            if opcion == "1":
                self.registrar_movimiento("ingreso")
            elif opcion == "2":
                self.registrar_movimiento("gasto")
            elif opcion == "3":
                self.mostrar_historial()
            elif opcion == "4":
                self.mostrar_resumen()
            elif opcion == "5":
                self.generar_grafico()
            elif opcion == "6":
                self.exportar_reporte()
            elif opcion == "7":
                self.vista.mostrar_mensaje_exito("¡Gracias por usar el Organizador de Gastos! Hasta pronto.")
                break

    def registrar_movimiento(self, tipo):
        """Maneja la lógica para registrar un nuevo movimiento."""
        try:
            monto, categoria, descripcion = self.vista.pedir_datos_movimiento(tipo)
            nuevo_movimiento = Movimiento(tipo, monto, categoria, descripcion)
            self.modelo.agregar_movimiento(nuevo_movimiento)
            self.vista.mostrar_mensaje_exito(f"{tipo.capitalize()} registrado correctamente.")
        except ValueError as e:
            self.vista.mostrar_mensaje_error(str(e))
        except Exception as e:
            self.vista.mostrar_mensaje_error(f"Ocurrió un error inesperado: {str(e)}")

    def mostrar_historial(self):
        """Maneja la lógica para mostrar el historial de movimientos."""
        self.vista.mostrar_movimientos(self.modelo.movimientos)

    def mostrar_resumen(self):
        """Maneja la lógica para mostrar el resumen financiero."""
        resumen = self.modelo.obtener_resumen()
        self.vista.mostrar_resumen(resumen)

    def generar_grafico(self):
        """Maneja la lógica para generar el gráfico de gastos."""
        datos_categorias = self.modelo.obtener_estadisticas_categorias()
        self.vista.generar_grafico(datos_categorias)

    def exportar_reporte(self):
        """Maneja la lógica para exportar los movimientos a CSV."""
        exito = self.modelo.exportar_csv()
        if exito:
            self.vista.mostrar_mensaje_exito("Reporte exportado exitosamente a data/reporte_movimientos.csv")
        else:
            self.vista.mostrar_mensaje_error("No hay datos para exportar.")

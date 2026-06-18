from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, FloatPrompt, IntPrompt
import matplotlib.pyplot as plt
import os

class ConsolaView:
    """
    Se encarga de mostrar la interfaz de usuario en la consola y capturar entradas.
    """

    def __init__(self):
        self.console = Console()

    def mostrar_menu(self):
        """Muestra el menú principal y retorna la opción seleccionada."""
        self.console.print("\n")
        self.console.print(Panel.fit("[bold blue]Organizador de Gastos Personales[/bold blue]", border_style="blue"))
        self.console.print("1. Registrar Ingreso")
        self.console.print("2. Registrar Gasto")
        self.console.print("3. Ver Historial de Movimientos")
        self.console.print("4. Ver Resumen y Balance")
        self.console.print("5. Generar Gráfico de Gastos por Categoría")
        self.console.print("6. Exportar Reporte a CSV")
        self.console.print("7. Salir")
        
        return Prompt.ask("Seleccione una opción", choices=["1", "2", "3", "4", "5", "6", "7"])

    def pedir_datos_movimiento(self, tipo):
        """Pide al usuario los datos para un nuevo movimiento."""
        self.console.print(f"\n[bold green]Registrar {tipo.capitalize()}[/bold green]")
        
        monto = FloatPrompt.ask("Ingrese el monto")
        
        if tipo == "gasto":
            categorias = ["Alimentación", "Transporte", "Vivienda", "Entretenimiento", "Salud", "Otros"]
            self.console.print("Categorías disponibles: " + ", ".join(categorias))
            categoria = Prompt.ask("Ingrese la categoría")
        else:
            categorias = ["Salario", "Ventas", "Regalos", "Otros"]
            self.console.print("Categorías disponibles: " + ", ".join(categorias))
            categoria = Prompt.ask("Ingrese la categoría")
            
        descripcion = Prompt.ask("Ingrese una descripción breve")
        
        return monto, categoria, descripcion

    def mostrar_mensaje_exito(self, mensaje):
        """Muestra un mensaje de éxito."""
        self.console.print(f"[bold green]✔ {mensaje}[/bold green]")

    def mostrar_mensaje_error(self, mensaje):
        """Muestra un mensaje de error."""
        self.console.print(f"[bold red]✖ Error: {mensaje}[/bold red]")

    def mostrar_movimientos(self, movimientos):
        """Muestra una tabla con el historial de movimientos."""
        if not movimientos:
            self.console.print("[yellow]No hay movimientos registrados aún.[/yellow]")
            return

        table = Table(title="Historial de Movimientos")
        table.add_column("ID", justify="right", style="cyan")
        table.add_column("Fecha", style="magenta")
        table.add_column("Tipo", style="green")
        table.add_column("Categoría", style="blue")
        table.add_column("Descripción")
        table.add_column("Monto", justify="right", style="yellow")

        for i, mov in enumerate(movimientos):
            tipo_color = "[green]Ingreso[/green]" if mov.tipo == "ingreso" else "[red]Gasto[/red]"
            monto_formateado = f"${mov.monto:.2f}"
            table.add_row(
                str(i),
                mov.fecha,
                tipo_color,
                mov.categoria,
                mov.descripcion,
                monto_formateado
            )

        self.console.print(table)

    def mostrar_resumen(self, resumen):
        """Muestra el resumen de ingresos, gastos y balance."""
        table = Table(title="Resumen Financiero", show_header=False)
        table.add_row("Total Ingresos", f"[green]${resumen['ingresos']:.2f}[/green]")
        table.add_row("Total Gastos", f"[red]${resumen['gastos']:.2f}[/red]")
        
        balance_color = "green" if resumen['balance'] >= 0 else "red"
        table.add_row("Balance Actual", f"[bold {balance_color}]${resumen['balance']:.2f}[/bold {balance_color}]")
        
        self.console.print(table)

    def generar_grafico(self, datos_categorias, ruta_guardado="docs/capturas/grafico_gastos.png"):
        """Genera y guarda un gráfico circular de los gastos por categoría."""
        if not datos_categorias:
            self.console.print("[yellow]No hay suficientes datos de gastos para generar un gráfico.[/yellow]")
            return

        try:
            # Asegurar que el directorio existe
            os.makedirs(os.path.dirname(ruta_guardado), exist_ok=True)
            
            categorias = list(datos_categorias.keys())
            montos = list(datos_categorias.values())
            
            plt.figure(figsize=(8, 8))
            plt.pie(montos, labels=categorias, autopct='%1.1f%%', startangle=140)
            plt.title('Distribución de Gastos por Categoría')
            plt.axis('equal')  # Asegura que el gráfico sea un círculo
            
            plt.savefig(ruta_guardado)
            plt.close()
            
            self.console.print(f"[bold green]✔ Gráfico generado exitosamente en: {ruta_guardado}[/bold green]")
        except Exception as e:
            self.mostrar_mensaje_error(f"No se pudo generar el gráfico: {str(e)}")

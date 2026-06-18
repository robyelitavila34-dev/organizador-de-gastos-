# Diagrama de Clases - Organizador de Gastos Personales

```mermaid
classDiagram
    class Movimiento {
        -str tipo
        -float monto
        -str categoria
        -str descripcion
        -str fecha
        +__init__(tipo, monto, categoria, descripcion, fecha)
        +to_dict() dict
        +from_dict(data) Movimiento
    }

    class GestorGastos {
        -list movimientos
        -str archivo_datos
        +__init__(archivo_datos)
        +agregar_movimiento(movimiento) void
        +eliminar_movimiento(indice) bool
        +obtener_resumen() dict
        +obtener_estadisticas_categorias() dict
        +guardar_datos() void
        +cargar_datos() void
        +exportar_csv(ruta_archivo) bool
    }

    class ConsolaView {
        -Console console
        +__init__()
        +mostrar_menu() str
        +pedir_datos_movimiento(tipo) tuple
        +mostrar_mensaje_exito(mensaje) void
        +mostrar_mensaje_error(mensaje) void
        +mostrar_movimientos(movimientos) void
        +mostrar_resumen(resumen) void
        +generar_grafico(datos_categorias, ruta) void
    }

    class MainController {
        -GestorGastos modelo
        -ConsolaView vista
        +__init__()
        +iniciar() void
        +registrar_movimiento(tipo) void
        +mostrar_historial() void
        +mostrar_resumen() void
        +generar_grafico() void
        +exportar_reporte() void
    }

    GestorGastos "1" --> "*" Movimiento : contiene
    MainController "1" --> "1" GestorGastos : utiliza
    MainController "1" --> "1" ConsolaView : utiliza
```

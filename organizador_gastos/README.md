# Organizador de Gastos Personales

## Descripción

El **Organizador de Gastos Personales** es una aplicación de consola desarrollada en Python que permite a los usuarios registrar, clasificar y analizar sus movimientos financieros (ingresos y gastos). La aplicación proporciona herramientas para generar estadísticas, visualizar datos mediante gráficos y exportar reportes en formato CSV.

Este proyecto fue desarrollado como trabajo final del curso de Programación Orientada a Objetos, aplicando correctamente los principios de POO, arquitectura MVC y buenas prácticas de desarrollo de software.

## Objetivo

Crear una herramienta práctica y funcional que ayude a los usuarios a:
- Registrar y categorizar sus movimientos financieros
- Visualizar su balance actual y estadísticas de gastos
- Generar reportes exportables en CSV
- Entender mejor sus patrones de gasto mediante gráficos

## Características Principales

- **Registrar Movimientos**: Agregar ingresos y gastos con categorización automática
- **Historial Completo**: Ver todos los movimientos registrados con detalles completos
- **Resumen Financiero**: Visualizar el total de ingresos, gastos y balance actual
- **Gráficos Estadísticos**: Generar gráficos circulares que muestren la distribución de gastos por categoría
- **Exportación de Reportes**: Exportar todos los movimientos a archivos CSV
- **Persistencia de Datos**: Los datos se guardan automáticamente en formato JSON
- **Interfaz Amigable**: Menú interactivo con validaciones y mensajes claros

## Tecnologías Utilizadas

- **Python 3.12**: Lenguaje de programación principal
- **pandas**: Procesamiento y análisis de datos
- **matplotlib**: Generación de gráficos y visualizaciones
- **rich**: Interfaz de consola mejorada con colores y tablas
- **pytest**: Framework para pruebas unitarias
- **GitHub**: Control de versiones y repositorio

## Arquitectura del Proyecto

El proyecto sigue el patrón **MVC (Modelo-Vista-Controlador)**:

### Modelo (Model)
- **Movimiento**: Clase que representa un movimiento financiero individual con atributos como tipo, monto, categoría, descripción y fecha
- **GestorGastos**: Clase que gestiona la colección de movimientos, realiza cálculos de estadísticas, y maneja la persistencia de datos

### Vista (View)
- **ConsolaView**: Clase responsable de toda la interacción con el usuario, incluyendo menús, tablas, gráficos y captura de entrada

### Controlador (Controller)
- **MainController**: Clase que conecta el modelo con la vista, orquestando el flujo de la aplicación y manejando la lógica de negocio

## Diagrama de Clases

![Diagrama de Clases](docs/capturas/diagrama_clases.png)

## Estructura del Proyecto

```
organizador_gastos/
│
├── app/
│   ├── models/
│   │   ├── movimiento.py          # Clase que representa un movimiento
│   │   └── gestor_gastos.py       # Gestor de movimientos y estadísticas
│   │
│   ├── views/
│   │   └── consola_view.py        # Interfaz de usuario en consola
│   │
│   ├── controllers/
│   │   └── main_controller.py     # Controlador principal
│   │
│   └── __init__.py
│
├── tests/
│   └── test_movimientos.py        # Pruebas unitarias
│
├── docs/
│   ├── diagrama_clases.md         # Diagrama en formato Mermaid
│   ├── diagrama_clases.png        # Diagrama renderizado
│   ├── proceso_desarrollo.md      # Documentación del proceso
│   └── capturas/                  # Capturas de pantalla
│       ├── pruebas_pytest.txt
│       └── grafico_gastos.png
│
├── data/
│   └── movimientos.json           # Archivo de datos (generado automáticamente)
│
├── main.py                        # Punto de entrada de la aplicación
├── requirements.txt               # Dependencias del proyecto
├── .gitignore                     # Archivos a ignorar en Git
├── README.md                      # Este archivo
└── LICENSE                        # Licencia del proyecto
```

## Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git

### Pasos de Instalación

1. **Clonar el repositorio**:
```bash
git clone https://github.com/usuario/organizador_gastos.git
cd organizador_gastos
```

2. **Crear un entorno virtual (opcional pero recomendado)**:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar las dependencias**:
```bash
pip install -r requirements.txt
```

## Ejecución

Para iniciar la aplicación:

```bash
python main.py
```

La aplicación mostrará un menú interactivo donde podrá:
1. Registrar ingresos
2. Registrar gastos
3. Ver el historial de movimientos
4. Ver el resumen financiero
5. Generar gráficos de gastos
6. Exportar reportes a CSV
7. Salir de la aplicación

## Pruebas

Para ejecutar las pruebas unitarias:

```bash
pytest
```

Para ejecutar las pruebas con más detalle:

```bash
pytest -v
```

### Cobertura de Pruebas

El proyecto incluye las siguientes pruebas:

1. **test_crear_movimiento_ingreso_valido**: Verifica que se puede crear un movimiento de ingreso correctamente
2. **test_gestor_calcula_balance_correctamente**: Verifica que el cálculo del balance es correcto
3. **test_movimiento_monto_invalido**: Verifica que se rechaza un monto negativo o cero
4. **test_movimiento_tipo_invalido**: Verifica que se rechaza un tipo de movimiento inválido

## Capturas de Pantalla

### Menú Principal
![Menú Principal](docs/capturas/menu_principal.png)

### Pruebas Ejecutadas
```
tests/test_movimientos.py::test_crear_movimiento_ingreso_valido PASSED
tests/test_movimientos.py::test_gestor_calcula_balance_correctamente PASSED
tests/test_movimientos.py::test_movimiento_monto_invalido PASSED
tests/test_movimientos.py::test_movimiento_tipo_invalido PASSED
```

### Gráfico de Gastos
![Gráfico de Gastos](docs/capturas/grafico_gastos.png)

## Aplicación de Conceptos de POO

El proyecto demuestra correctamente los siguientes conceptos de Programación Orientada a Objetos:

### Encapsulamiento
- Los atributos de las clases son privados (convención con guion bajo)
- Se proporcionan métodos públicos para acceder y modificar los datos

### Responsabilidad Única
- Cada clase tiene una responsabilidad clara:
  - `Movimiento`: Representa un movimiento individual
  - `GestorGastos`: Gestiona la colección y estadísticas
  - `ConsolaView`: Maneja la interfaz de usuario
  - `MainController`: Orquesta el flujo de la aplicación

### Validaciones
- Las validaciones se realizan en las clases apropiadas
- Se lanzan excepciones `ValueError` cuando los datos son inválidos

### Métodos Especializados
- Cada método tiene un propósito específico y bien definido
- Se evita la duplicación de código mediante métodos reutilizables

## Proceso de Desarrollo

Para más detalles sobre el proceso de desarrollo, consulte el archivo [docs/proceso_desarrollo.md](docs/proceso_desarrollo.md).

## Mejoras Futuras

- Agregar autenticación de usuarios
- Implementar una base de datos relacional (SQLite, PostgreSQL)
- Crear una interfaz gráfica (GUI) con tkinter o PyQt
- Agregar filtros avanzados por fecha y categoría
- Implementar presupuestos y alertas
- Generar reportes mensuales automáticos
- Agregar soporte para múltiples monedas

## Integrantes

- Estudiante 1
- Estudiante 2
- Estudiante 3

## Licencia

Este proyecto está bajo la licencia MIT. Consulte el archivo [LICENSE](LICENSE) para más detalles.

---

**Desarrollado como trabajo final del curso de Programación Orientada a Objetos**

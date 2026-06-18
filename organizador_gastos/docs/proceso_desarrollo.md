# Proceso de Desarrollo - Organizador de Gastos Personales

## 1. Idea Inicial

Se decidió desarrollar un **Organizador de Gastos Personales** porque es una herramienta práctica y útil que muchas personas necesitan en su día a día. La idea surge de la necesidad común de tener un control claro sobre los ingresos y gastos personales, sin la complejidad de aplicaciones financieras profesionales.

### Problema a Resolver
Muchas personas no tienen una forma sencilla de registrar y analizar sus gastos, lo que dificulta:
- Entender en qué se gasta el dinero
- Identificar patrones de gasto
- Hacer presupuestos realistas
- Tomar decisiones financieras informadas

## 2. Análisis del Problema

### Usuarios Objetivo
- Estudiantes que desean controlar sus gastos
- Personas que buscan mejorar su educación financiera
- Cualquier persona que quiera un control básico pero efectivo de sus finanzas

### Requisitos Funcionales
- Registrar movimientos (ingresos y gastos)
- Clasificar movimientos por categoría
- Visualizar el balance actual
- Generar estadísticas y gráficos
- Exportar datos a CSV
- Persistencia de datos

### Requisitos No Funcionales
- Interfaz amigable y fácil de usar
- Validación de datos
- Código bien estructurado y documentado
- Pruebas unitarias

## 3. Diseño de la Solución

### Arquitectura MVC

Se decidió usar el patrón **MVC** para separar claramente las responsabilidades:

#### Modelo (Model)
- **Movimiento**: Representa un movimiento financiero individual
  - Atributos: tipo, monto, categoría, descripción, fecha
  - Métodos: validación, conversión a diccionario

- **GestorGastos**: Gestiona la colección de movimientos
  - Responsabilidades: agregar, eliminar, calcular estadísticas, guardar/cargar datos

#### Vista (View)
- **ConsolaView**: Interfaz de usuario en consola
  - Responsabilidades: mostrar menús, tablas, gráficos, capturar entrada del usuario

#### Controlador (Controller)
- **MainController**: Orquesta la aplicación
  - Responsabilidades: conectar modelo y vista, manejar flujo de la aplicación

### Clases Principales

```
Movimiento
├── Atributos: tipo, monto, categoria, descripcion, fecha
└── Métodos: to_dict(), from_dict()

GestorGastos
├── Atributos: movimientos[], archivo_datos
├── Métodos: agregar_movimiento(), eliminar_movimiento()
├── Métodos: obtener_resumen(), obtener_estadisticas_categorias()
├── Métodos: guardar_datos(), cargar_datos(), exportar_csv()

ConsolaView
├── Métodos: mostrar_menu(), pedir_datos_movimiento()
├── Métodos: mostrar_movimientos(), mostrar_resumen()
├── Métodos: generar_grafico()

MainController
├── Atributos: modelo, vista
├── Métodos: iniciar(), registrar_movimiento()
├── Métodos: mostrar_historial(), mostrar_resumen()
├── Métodos: generar_grafico(), exportar_reporte()
```

## 4. Implementación

### Fase 1: Estructura Base
- Crear la estructura de carpetas (app/models, app/views, app/controllers, tests, docs)
- Implementar la clase `Movimiento` con validaciones
- Crear el archivo `main.py` como punto de entrada

### Fase 2: Modelo de Datos
- Implementar `GestorGastos` con operaciones CRUD básicas
- Agregar persistencia de datos en JSON
- Implementar cálculo de estadísticas

### Fase 3: Interfaz de Usuario
- Implementar `ConsolaView` con menú interactivo
- Agregar tablas con `rich` para mejor visualización
- Implementar generación de gráficos con `matplotlib`

### Fase 4: Controlador
- Implementar `MainController` que conecta modelo y vista
- Agregar manejo de errores y validaciones
- Crear el bucle principal de la aplicación

### Fase 5: Pruebas
- Escribir pruebas unitarias con `pytest`
- Incluir pruebas válidas e inválidas
- Verificar cobertura de casos importantes

### Librerías Utilizadas

| Librería | Versión | Propósito |
|----------|---------|----------|
| pandas | 2.2.0 | Procesamiento y análisis de datos |
| matplotlib | 3.8.2 | Generación de gráficos |
| rich | 13.7.0 | Interfaz de consola mejorada |
| pytest | 8.0.0 | Framework de pruebas |

## 5. Pruebas

### Pruebas Implementadas

#### Pruebas Válidas
1. **test_crear_movimiento_ingreso_valido**: Verifica que se puede crear un movimiento de ingreso con datos válidos
2. **test_gestor_calcula_balance_correctamente**: Verifica que el cálculo de balance es correcto con múltiples movimientos

#### Pruebas Inválidas
1. **test_movimiento_monto_invalido**: Verifica que se rechaza un monto negativo o cero
2. **test_movimiento_tipo_invalido**: Verifica que se rechaza un tipo de movimiento no permitido

### Resultados de Pruebas

```
tests/test_movimientos.py::test_crear_movimiento_ingreso_valido PASSED
tests/test_movimientos.py::test_gestor_calcula_balance_correctamente PASSED
tests/test_movimientos.py::test_movimiento_monto_invalido PASSED
tests/test_movimientos.py::test_movimiento_tipo_invalido PASSED

4 passed in 2.02s
```

## 6. Dificultades Encontradas

### Dificultad 1: Separación de Responsabilidades
**Problema**: Inicialmente, se tendía a mezclar la lógica de negocio con la interfaz de usuario.
**Solución**: Se implementó correctamente el patrón MVC, asegurando que cada clase tenga una responsabilidad única y bien definida.

### Dificultad 2: Persistencia de Datos
**Problema**: Decidir entre JSON, CSV o una base de datos.
**Solución**: Se eligió JSON para simplificar, con la capacidad de exportar a CSV cuando sea necesario.

### Dificultad 3: Validaciones
**Problema**: Dónde colocar las validaciones (en el modelo o en la vista).
**Solución**: Se colocaron en el modelo para asegurar que los datos siempre sean válidos, independientemente de cómo se creen.

### Dificultad 4: Interfaz de Usuario
**Problema**: Hacer la consola amigable y profesional.
**Solución**: Se utilizó la librería `rich` para crear tablas, paneles y mensajes con colores.

## 7. Mejoras Futuras

### Corto Plazo
- Agregar filtros por fecha y categoría
- Implementar edición de movimientos
- Agregar presupuestos mensuales

### Mediano Plazo
- Crear una interfaz gráfica con tkinter
- Implementar base de datos SQLite
- Agregar autenticación de usuarios

### Largo Plazo
- Migrar a una aplicación web con Django/Flask
- Agregar sincronización en la nube
- Implementar análisis predictivo con Machine Learning
- Crear aplicación móvil

## 8. Conclusiones

El proyecto demuestra correctamente la aplicación de:
- **Programación Orientada a Objetos**: Clases bien diseñadas con responsabilidades claras
- **Arquitectura MVC**: Separación clara entre modelo, vista y controlador
- **Buenas Prácticas**: Código comentado, validaciones, pruebas unitarias
- **Herramientas Profesionales**: GitHub, pytest, librerías externas

El Organizador de Gastos Personales es una aplicación funcional, bien estructurada y lista para ser utilizada, demostrando que es posible crear software profesional aplicando correctamente los principios de POO.

---

**Fecha de Finalización**: Junio 2026

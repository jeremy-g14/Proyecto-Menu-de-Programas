# SEMESTRAL - Launcher (PyQt5)

## Descripción

Este proyecto implementa un lanzador gráfico en **PyQt5** con pantalla de bienvenida, menú lateral y transiciones animadas para centralizar distintos módulos académicos (árboles binarios, cadenas, calculadora, expresiones regulares y grafos), utilizando:

- Python
- PyQt5 (`QStackedWidget`, `QPropertyAnimation`, `QParallelAnimationGroup`)
- Módulos dinámicos en subcarpetas

## Estructura del proyecto


```

semestral-launcher/
│
├── main.py
├── ARBOLES BINARIOS/
├── CADENAS/
├── CALCULADORA/
├── FORMULARIOS DE EXPRESIONES/
├── GRAFO/
├── README.md
└── .gitignore

```

## Ejecutar el proyecto

Instalar dependencia:

```bash
pip install PyQt5

```

Ejecutar el launcher:

```bash
python main.py

```

## Módulos incluidos

```
Árboles Binarios (arboles_bst.BSTWidget)
Clasificador de Cadenas (Clasificador_Cadenas.ClasificadorCadenas)
Comparador de Cadenas (comparador_cadenas.ComparadorCadenas)
Calculadora (pyclac.PyCalcWidget)
Formulario/Expresiones (ExprecionesRegulares.RegistroWidget)
Grafo I7 / Grafo I9 (grafo7.Grafo7Widget, grafo9.Grafo9Widget)

```

## Autor
```
Jeremy Gonzales
```

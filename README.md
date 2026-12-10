# Aprende Python

Repositorio en el que se explora Python desde 0 hasta las librerías más usadas en el análisis de datos. Está compuesto por 27 notebooks en español, con explicaciones, ejemplos y ejercicios. No se requiere experiencia previa en programación.

## ¿Cómo empezar?

**En Google Colab (sin instalar nada):** haga clic en el botón de Colab de cualquier notebook de la tabla de [contenido](#contenido).

**En local:** se requiere Python 3.10 o superior (Scikit-learn y las demás librerías recientes pueden pedir una versión más nueva).

```bash
git clone https://github.com/DeiberD/Learn-Python.git
cd Learn-Python
python3 -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Si tiene algún problema, consulte la [guía de instalación](docs/instalacion.md).

Los notebooks que usan archivos tienen al inicio una **celda de configuración**, que prepara todo tanto en local como en Colab. Siempre se debe ejecutar primero.

## Contenido

Los notebooks están numerados en el orden sugerido. Si ya conoce Python, puede iniciar en el módulo 4.

### Módulo 1. Fundamentos

# | Notebook | Temas | Colab
--|----------|-------|------
1 | [Tipos de datos y expresiones](notebooks/1_fundamentos/01_tipos_de_datos_y_expresiones.ipynb) | Variables, tipos, operadores, entrada y salida | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/1_fundamentos/01_tipos_de_datos_y_expresiones.ipynb)
2 | [Funciones](notebooks/1_fundamentos/02_funciones.ipynb) | Parámetros, retorno, documentación | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/1_fundamentos/02_funciones.ipynb)
3 | [Estructuras condicionales](notebooks/1_fundamentos/03_estructuras_condicionales.ipynb) | if, elif, else, match | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/1_fundamentos/03_estructuras_condicionales.ipynb)
4 | [Estructuras cíclicas I](notebooks/1_fundamentos/04_estructuras_ciclicas_i.ipynb) | while, break, continue | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/1_fundamentos/04_estructuras_ciclicas_i.ipynb)
5 | [Estructuras cíclicas II](notebooks/1_fundamentos/05_estructuras_ciclicas_ii.ipynb) | for, range, enumerate, zip | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/1_fundamentos/05_estructuras_ciclicas_ii.ipynb)

### Módulo 2. Estructuras de datos

# | Notebook | Temas | Colab
--|----------|-------|------
6 | [Cadenas](notebooks/2_estructuras_de_datos/06_cadenas.ipynb) | Operadores, métodos, f-strings | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/2_estructuras_de_datos/06_cadenas.ipynb)
7 | [Listas](notebooks/2_estructuras_de_datos/07_listas.ipynb) | Métodos, comprensión, copias | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/2_estructuras_de_datos/07_listas.ipynb)
8 | [Tuplas](notebooks/2_estructuras_de_datos/08_tuplas.ipynb) | Desempacar, namedtuple | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/2_estructuras_de_datos/08_tuplas.ipynb)
9 | [Arreglos y matrices](notebooks/2_estructuras_de_datos/09_arreglos_y_matrices.ipynb) | Vectores, matrices, transpuesta | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/2_estructuras_de_datos/09_arreglos_y_matrices.ipynb)
10 | [Diccionarios](notebooks/2_estructuras_de_datos/10_diccionarios.ipynb) | Métodos, comprensión, Counter | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/2_estructuras_de_datos/10_diccionarios.ipynb)
11 | [Conjuntos](notebooks/2_estructuras_de_datos/11_conjuntos.ipynb) | Unión, intersección, diferencia | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/2_estructuras_de_datos/11_conjuntos.ipynb)

### Módulo 3. Python intermedio

# | Notebook | Temas | Colab
--|----------|-------|------
12 | [JSON](notebooks/3_python_intermedio/12_json.ipynb) | Serializar, leer desde internet, filtrar | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/3_python_intermedio/12_json.ipynb)
13 | [Archivos](notebooks/3_python_intermedio/13_archivos.ipynb) | Lectura, escritura, CSV, pickle | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/3_python_intermedio/13_archivos.ipynb)
14 | [Manejo de excepciones](notebooks/3_python_intermedio/14_excepciones.ipynb) | try, except, finally, raise | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/3_python_intermedio/14_excepciones.ipynb)
15 | [Funciones y módulos](notebooks/3_python_intermedio/15_funciones_y_modulos.ipynb) | Alcance, lambda, recursión, paquetes | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/3_python_intermedio/15_funciones_y_modulos.ipynb)
16 | [Programación orientada a objetos](notebooks/3_python_intermedio/16_programacion_orientada_a_objetos.ipynb) | Clases, herencia, encapsulamiento | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/3_python_intermedio/16_programacion_orientada_a_objetos.ipynb)

### Módulo 4. Análisis de datos

# | Notebook | Temas | Colab
--|----------|-------|------
17 | [Manejo de librerías](notebooks/4_analisis_de_datos/17_manejo_de_librerias.ipynb) | Primer vistazo a Numpy, Matplotlib y Pandas | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/17_manejo_de_librerias.ipynb)
18 | [Numpy](notebooks/4_analisis_de_datos/18_numpy.ipynb) | Arreglos, vectorización, álgebra lineal | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/18_numpy.ipynb)
19 | [Pandas I: fundamentos](notebooks/4_analisis_de_datos/19_pandas_i_fundamentos.ipynb) | Cargar, seleccionar, filtrar | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/19_pandas_i_fundamentos.ipynb)
20 | [Pandas II: limpieza de datos](notebooks/4_analisis_de_datos/20_pandas_ii_limpieza_de_datos.ipynb) | Faltantes, repetidos, atípicos, tipos | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/20_pandas_ii_limpieza_de_datos.ipynb)
21 | [Pandas III: agrupar y combinar](notebooks/4_analisis_de_datos/21_pandas_iii_agrupar_y_combinar.ipynb) | merge, groupby, tablas dinámicas | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/21_pandas_iii_agrupar_y_combinar.ipynb)
22 | [Series de tiempo](notebooks/4_analisis_de_datos/22_series_de_tiempo.ipynb) | Fechas, resample, media móvil | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/22_series_de_tiempo.ipynb)
23 | [Matplotlib](notebooks/4_analisis_de_datos/23_matplotlib.ipynb) | Tipos de gráficas, subplots, anotaciones | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/23_matplotlib.ipynb)
24 | [Seaborn](notebooks/4_analisis_de_datos/24_seaborn.ipynb) | Gráficas estadísticas | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/24_seaborn.ipynb)
25 | [Estadística](notebooks/4_analisis_de_datos/25_estadistica.ipynb) | Descriptiva, pruebas de hipótesis, regresión | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/25_estadistica.ipynb)
26 | [Análisis exploratorio](notebooks/4_analisis_de_datos/26_analisis_exploratorio.ipynb) | Proyecto completo de principio a fin | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/26_analisis_exploratorio.ipynb)
27 | [Introducción a Scikit-learn](notebooks/4_analisis_de_datos/27_introduccion_scikit_learn.ipynb) | Regresión, clasificación, agrupamiento | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DeiberD/Learn-Python/blob/main/notebooks/4_analisis_de_datos/27_introduccion_scikit_learn.ipynb)

## Estructura del repositorio

```
Learn-Python/
├── notebooks/
│   ├── 1_fundamentos/
│   ├── 2_estructuras_de_datos/
│   ├── 3_python_intermedio/
│   └── 4_analisis_de_datos/
├── datos/              Conjuntos de datos simulados
├── docs/               Guías y bibliografía
├── scripts/            Programa que genera los datos
└── requirements.txt    Librerías necesarias
```

## Documentación

*   [Guía de instalación](docs/instalacion.md): Cómo ejecutar los notebooks y solucionar problemas comunes.
*   [Glosario](docs/glosario.md): Términos usados en los notebooks.
*   [Guía de estilo](docs/guia_de_estilo.md): Cómo escribir o modificar un notebook.
*   [Descripción de los datos](datos/README.md): Columnas de cada archivo.
*   [Bibliografía](docs/bibliografia.md): Libros, documentación y fuentes.

## Créditos

Los notebooks 1 a 10, 12 a 15 y 17 parten del material de [Andres930410/computer_programing](https://github.com/Andres930410/computer_programing), y usan archivos de [arleserp/MinTIC2022](https://github.com/arleserp/MinTIC2022). Más detalles en la [bibliografía](docs/bibliografia.md).

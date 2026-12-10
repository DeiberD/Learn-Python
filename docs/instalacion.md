# Guía de instalación

## Opción 1: Google Colab

Es la opción más sencilla, solo se requiere una cuenta de Google.

1.   Abra el notebook con el botón de Colab que aparece en el [README](../README.md).
2.   Ejecute la primera celda de código. En los notebooks que usan archivos es la celda de configuración.
3.   Ejecute las demás celdas en orden con Shift + Enter.

Los cambios no se guardan en este repositorio. Para conservarlos utilice *Archivo > Guardar una copia en Drive*.

## Opción 2: En local

### 1. Instalar Python

Descargue Python desde [python.org](https://www.python.org/downloads/). En Windows marque la casilla **Add python.exe to PATH** durante la instalación. Para comprobarlo:

```bash
python3 --version      # En Windows: python --version
```

### 2. Descargar el repositorio

```bash
git clone https://github.com/DeiberD/Learn-Python.git
cd Learn-Python
```

Si no tiene Git, use el botón *Code > Download ZIP* de GitHub y descomprima el archivo.

### 3. Crear un entorno virtual

Un entorno virtual aísla las librerías de este proyecto de las de otros.

```bash
python3 -m venv .venv
source .venv/bin/activate      # Linux y macOS
.venv\Scripts\activate         # Windows
```

### 4. Instalar las librerías y abrir Jupyter

```bash
pip install -r requirements.txt
jupyter lab
```

También puede abrir la carpeta en VS Code con la extensión Jupyter y escoger el entorno .venv como kernel.

## Ejecutar las celdas

*   Algunas celdas usan input y esperan a que se escriba un dato. Mientras tanto, el notebook no continúa.
*   Algunas celdas generan un error **a propósito**, para mostrar qué ocurre. En Jupyter no detienen la ejecución completa, pero en Colab la opción *Ejecutar todo* se detiene en ellas: continúe con la celda siguiente.
*   Los notebooks 12 y 13 (y el 17) crean una carpeta llamada trabajo, que Git ignora y se puede borrar sin problema.

## Problemas comunes

Problema | Solución
---------|---------
ModuleNotFoundError | Active el entorno virtual y ejecute pip install -r requirements.txt
FileNotFoundError | Ejecute la celda de configuración del inicio del notebook
NameError | Ejecute las celdas anteriores en orden
Una celda no termina | Puede estar esperando un dato, o ser un ciclo infinito. Detenga el kernel
Las tildes se ven mal al leer un archivo | Agregue encoding="utf-8" al abrirlo
PowerShell no permite activar el entorno | Ejecute Set-ExecutionPolicy -Scope Process RemoteSigned

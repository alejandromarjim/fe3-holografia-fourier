# Holografía y óptica de Fourier

*[English below](#english)*

Código de partida para las dos partes de la práctica: el microscopio holográfico digital (Parte 1) y el filtrado espacial de la imagen de una cámara web (Parte 2). Se puede trabajar en **MATLAB** o en **Python**.

**Carpetas:** elija la de MATLAB o la de Python; las dos hacen lo mismo.
- `matlab/`: los programas de MATLAB (en `matlab/en/`, con los comentarios en inglés).
- `python/`: los mismos programas en Python, como archivos `.py` y como cuadernos de Jupyter `.ipynb` (en `python/en/`, con los comentarios en inglés), y `requirements.txt` con las librerías.

**Descargar:** botón verde «Code» → «Download ZIP» y descomprima la carpeta.

## Opción 1: MATLAB (carpeta `matlab/`)

| Archivo | Para qué |
|---|---|
| `matlab/prueba_camara.m` | Comprobar que la cámara funciona: la abre, toma una imagen y la libera. Es el código del guion. |
| `matlab/starter_code_holography.m` | Código de partida de la Parte 1. A partir de aquí se escribe el resto. |
| `matlab/en/camera_test.m` | `prueba_camara.m` con los comentarios en inglés. |

Los fragmentos cortos de la Parte 2 (transformada de Fourier, coordenadas, máscaras y filtrado) están en el guion.

**Necesita:** MATLAB con *Image Acquisition Toolbox*, *Image Processing Toolbox* y *Computer Vision Toolbox* (para `insertText`), y el paquete de soporte para cámaras genéricas (adaptador `winvideo`): *Home → Add-Ons → Get Hardware Support Packages*, buscar «OS Generic Video Interface». La cámara integrada suele ser la 1 y la USB la 2.

## Opción 2: Python (carpeta `python/`, sin MATLAB)

| Archivo | Para qué |
|---|---|
| `python/prueba_camara.py` y `.ipynb` | Prueba de la cámara, como `prueba_camara.m`. |
| `python/starter_code_holography.py` y `.ipynb` | Código de partida de la Parte 1. Sin cámara, usa un objeto de prueba. |
| `python/fragmentos_fourier.py` y `.ipynb` | Los fragmentos de código del guion (espectro, coordenadas, máscara, filtrado y energía del gradiente) en Python, con una tabla de equivalencias MATLAB → Python. |
| `python/en/` | `camera_test` y `fourier_fragments` con los comentarios en inglés. |

**Librerías** (`python/requirements.txt`): numpy, matplotlib, opencv-python y jupyter. En OpenCV las cámaras se numeran desde 0: la integrada suele ser la 0 y la USB la 1 (`ID_camara`).

**Instalación (una vez):**
1. Instale Python 3.9 o posterior. Lo más sencillo es [Anaconda](https://www.anaconda.com/download), que ya trae casi todo; también vale Python de [python.org](https://www.python.org/downloads/).
2. Abra una terminal (en Windows, *Anaconda Prompt*), entre en la carpeta `python/` del repositorio e instale las librerías:
   ```
   pip install -r requirements.txt
   ```

**Uso:** los archivos `.py` se ejecutan con `python archivo.py` desde la carpeta `python/`. Los cuadernos `.ipynb` se abren con Jupyter (`jupyter notebook` o `jupyter lab` en la carpeta `python/`), con VS Code o subiéndolos a Google Colab; se ejecutan celda a celda (Mayús + Intro). Los cuadernos que usan la cámara deben ejecutarse en el ordenador del laboratorio, no en Google Colab.

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
# English: Holography and Fourier Optics

Starter code for the two parts of the experiment: the digital holographic microscope (Part 1) and the spatial filtering of a webcam image (Part 2). You can work in **MATLAB** or in **Python**.

**Folders:** choose the MATLAB one or the Python one; both do the same.
- `matlab/`: the MATLAB programs (in `matlab/en/`, with comments in English).
- `python/`: the same programs in Python, as `.py` files and as Jupyter notebooks `.ipynb` (in `python/en/`, with comments in English), and `requirements.txt` with the libraries.

**Download:** green “Code” button → “Download ZIP” and unzip the folder.

## Option 1: MATLAB (`matlab/` folder)

| File | Purpose |
|---|---|
| `matlab/en/camera_test.m` | Check that the camera works: it opens it, takes an image and releases it. This is the code in the lab script. |
| `matlab/starter_code_holography.m` | Starter code for Part 1 (comments in Spanish). The rest is written from here. |
| `matlab/prueba_camara.m` | Spanish version of `matlab/en/camera_test.m`. |

The short fragments of Part 2 (Fourier transform, coordinates, masks and filtering) are in the lab script.

**Requires:** MATLAB with the *Image Acquisition Toolbox*, the *Image Processing Toolbox* and the *Computer Vision Toolbox* (for `insertText`), and the support package for generic cameras (`winvideo` adaptor): *Home → Add-Ons → Get Hardware Support Packages*, search for “OS Generic Video Interface”. The built-in camera is usually 1 and the USB one 2.

## Option 2: Python (`python/` folder, without MATLAB)

| File | Purpose |
|---|---|
| `python/en/camera_test.py` and `.ipynb` | Camera test, like `camera_test.m`. |
| `python/starter_code_holography.py` and `.ipynb` | Starter code for Part 1 (comments in Spanish). Without a camera it uses a test object. |
| `python/en/fourier_fragments.py` and `.ipynb` | The code fragments of the lab script (spectrum, coordinates, mask, filtering and gradient energy) in Python, with a MATLAB → Python equivalence table. |
| `python/` | Spanish versions: `prueba_camara` and `fragmentos_fourier`. |

**Libraries** (`python/requirements.txt`): numpy, matplotlib, opencv-python and jupyter. In OpenCV cameras are numbered from 0: the built-in one is usually 0 and the USB one 1 (`ID_camara`).

**Installation (once):**
1. Install Python 3.9 or later. The easiest option is [Anaconda](https://www.anaconda.com/download), which already includes almost everything; Python from [python.org](https://www.python.org/downloads/) also works.
2. Open a terminal (on Windows, *Anaconda Prompt*), go into the `python/` folder of the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```

**Usage:** the `.py` files run with `python file.py` from the `python/` folder. The `.ipynb` notebooks open with Jupyter (`jupyter notebook` or `jupyter lab` in the `python/` folder), with VS Code or by uploading them to Google Colab; run them cell by cell (Shift + Enter). The notebooks that use the camera must run on the lab computer, not on Google Colab.

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.

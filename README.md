# Holografía y óptica de Fourier con MATLAB

*[English below](#english)*

Código de partida para las dos partes de la práctica: el microscopio holográfico digital y el filtrado espacial de la imagen de una cámara web.

| Archivo | Para qué |
|---|---|
| `prueba_camara.m` | Comprobar que la cámara funciona: la abre, toma una imagen y la libera. Es el código del guion. |
| `starter_code_holography.m` | Código de partida de la Parte 1 (microscopio holográfico). A partir de aquí se escribe el resto. |
| `en/camera_test.m` | Versión de `prueba_camara.m` con los comentarios en inglés. |

Los fragmentos cortos de la Parte 2 (transformada de Fourier, coordenadas, máscaras y filtrado) están en el guion: se escriben a mano, porque entenderlos es parte de la práctica.

**Programas necesarios**
- MATLAB con *Image Acquisition Toolbox*, *Image Processing Toolbox* y *Computer Vision Toolbox* (para `insertText`).
- El paquete de soporte de *Image Acquisition Toolbox* para cámaras genéricas (adaptador `winvideo`): *Home → Add-Ons → Get Hardware Support Packages*, buscar «OS Generic Video Interface».
- Una cámara web USB.

**Antes de empezar:** el número de la cámara suele ser 1 para la integrada y 2 para la USB. Con `imaqhwinfo('winvideo')` se ven las disponibles.

**Descargar:** botón verde «Code» → «Download ZIP». Descomprima la carpeta y ábrala en MATLAB como carpeta de trabajo.

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
## English: Holography and Fourier Optics with MATLAB

Starter code for the two parts of the experiment: the digital holographic microscope and the spatial filtering of a webcam image.

| File | Purpose |
|---|---|
| `en/camera_test.m` | Check that the camera works: it opens it, takes an image and releases it. This is the code in the lab script. |
| `starter_code_holography.m` | Starter code for Part 1 (holographic microscope), with comments in Spanish. The rest is written from here. |
| `prueba_camara.m` | Spanish version of `en/camera_test.m`. |

The short fragments of Part 2 (Fourier transform, coordinates, masks and filtering) are in the lab script: they are typed by hand, because understanding them is part of the experiment.

**Required software**
- MATLAB with the *Image Acquisition Toolbox*, the *Image Processing Toolbox* and the *Computer Vision Toolbox* (for `insertText`).
- The *Image Acquisition Toolbox* support package for generic cameras (`winvideo` adaptor): *Home → Add-Ons → Get Hardware Support Packages*, search for “OS Generic Video Interface”.
- A USB webcam.

**Before starting:** the camera number is usually 1 for the built-in camera and 2 for the USB one. `imaqhwinfo('winvideo')` lists the available cameras.

**Download:** green “Code” button → “Download ZIP”. Unzip the folder and open it in MATLAB as the working folder.

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.

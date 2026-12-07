# fragmentos_fourier.py  (Fisica Experimental III, holografia y optica de Fourier)
# Los fragmentos de codigo del guion, escritos en Python, aplicados a una
# imagen de prueba (una rejilla). En la practica, img es la imagen en
# escala de grises de la camara (ver prueba_camara.py).
import numpy as np
import matplotlib.pyplot as plt

# Imagen de prueba: una rejilla de lineas cada 16 pixeles
filas, columnas = 480, 640
yy, xx = np.mgrid[0:filas, 0:columnas]
img = ((xx % 16 < 3) | (yy % 16 < 3)).astype(float)

# --- Parte 2: espectro (MATLAB: fftshift(fft2(img))) ---
F = np.fft.fftshift(np.fft.fft2(img))
Espectro_Visual = np.log(1 + np.abs(F))   # escala logaritmica para verlo

# --- Parte 2: sistema de coordenadas (MATLAB: meshgrid) ---
# Creamos mallas de coordenadas de 1 a N
X, Y = np.meshgrid(np.arange(1, columnas + 1), np.arange(1, filas + 1))
# Desplazamos el origen al centro de la imagen
X = X - columnas / 2
Y = Y - filas / 2
# Matriz de distancias al cuadrado desde el centro
R2 = X**2 + Y**2

# --- Parte 2: mascara paso-bajo de radio r0 (ejemplo del guion) ---
r0 = 30
H = R2 <= r0**2

# --- Parte 2: aplicacion y transformada inversa ---
G = F * H
img_filtrada = np.abs(np.fft.ifft2(np.fft.ifftshift(G)))

# --- Parte 1: energia del gradiente (curva de enfoque) ---
# MATLAB: [Gx, Gy] = gradient(I). Ojo: numpy devuelve primero la
# derivada a lo largo de las filas (y) y despues la de las columnas (x)
I = img
Gy, Gx = np.gradient(I)
nitidez = np.sum(Gx**2 + Gy**2)
print(f'nitidez de la imagen original: {nitidez:.0f}')
Gy, Gx = np.gradient(img_filtrada)
print(f'nitidez de la imagen filtrada: {np.sum(Gx**2 + Gy**2):.0f}')

fig, ax = plt.subplots(1, 3, figsize=(13, 4))
ax[0].imshow(img, cmap='gray')
ax[0].set_title('Imagen original')
ax[1].imshow(Espectro_Visual, cmap='gray')
ax[1].contour(H, levels=[0.5], colors='r')
ax[1].set_title('Espectro y mascara')
ax[2].imshow(img_filtrada, cmap='gray')
ax[2].set_title('Imagen filtrada')
for a in ax:
    a.axis('off')
plt.show()

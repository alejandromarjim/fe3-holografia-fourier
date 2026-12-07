# fourier_fragments.py  (Experimental Physics III, holography and Fourier optics)
# The code fragments of the lab script, written in Python, applied to a
# test image (a grid). In the lab, img is the greyscale image from the
# camera (see camera_test.py).
import numpy as np
import matplotlib.pyplot as plt

# Test image: a grid of lines every 16 pixels
filas, columnas = 480, 640
yy, xx = np.mgrid[0:filas, 0:columnas]
img = ((xx % 16 < 3) | (yy % 16 < 3)).astype(float)

# --- Part 2: spectrum (MATLAB: fftshift(fft2(img))) ---
F = np.fft.fftshift(np.fft.fft2(img))
Espectro_Visual = np.log(1 + np.abs(F))   # logarithmic scale to display it

# --- Part 2: coordinate system (MATLAB: meshgrid) ---
# Create coordinate grids from 1 to N
X, Y = np.meshgrid(np.arange(1, columnas + 1), np.arange(1, filas + 1))
# Shift the origin to the centre of the image
X = X - columnas / 2
Y = Y - filas / 2
# Matrix of squared distances from the centre
R2 = X**2 + Y**2

# --- Part 2: low-pass mask of radius r0 (example in the lab script) ---
r0 = 30
H = R2 <= r0**2

# --- Part 2: application and inverse transform ---
G = F * H
img_filtrada = np.abs(np.fft.ifft2(np.fft.ifftshift(G)))

# --- Part 1: gradient energy (focus curve) ---
# MATLAB: [Gx, Gy] = gradient(I). Note: numpy returns first the
# derivative along the rows (y) and then along the columns (x)
I = img
Gy, Gx = np.gradient(I)
sharpness = np.sum(Gx**2 + Gy**2)
print(f'sharpness of the original image: {sharpness:.0f}')
Gy, Gx = np.gradient(img_filtrada)
print(f'sharpness of the filtered image: {np.sum(Gx**2 + Gy**2):.0f}')

fig, ax = plt.subplots(1, 3, figsize=(13, 4))
ax[0].imshow(img, cmap='gray')
ax[0].set_title('Original image')
ax[1].imshow(Espectro_Visual, cmap='gray')
ax[1].contour(H, levels=[0.5], colors='r')
ax[1].set_title('Spectrum and mask')
ax[2].imshow(img_filtrada, cmap='gray')
ax[2].set_title('Filtered image')
for a in ax:
    a.axis('off')
plt.show()

# =========================================================================
# PRACTICA: Optica Computacional
# PARTE 1: Microscopio Holografico Digital (codigo de partida, Python)
# Version en Python de starter_code_holography.m
# =========================================================================
import sys
import time
import numpy as np
import cv2
import matplotlib.pyplot as plt

# --- 1. INICIALIZACION Y CAPTURA DE HARDWARE ---
# Camara USB externa: en OpenCV suele ser la 1 (la integrada, la 0)
ID_camara = 1
print(f'Conectando a la camara USB (ID {ID_camara})...')
api = cv2.CAP_DSHOW if sys.platform.startswith('win') else cv2.CAP_ANY
cam = cv2.VideoCapture(ID_camara, api)
if cam.isOpened():
    print('Coloque el Target A (texto/rostro) frente a la camara.')
    print('Capturando en 5 segundos...')
    t0 = time.time()
    while time.time() - t0 < 5:          # vista previa para encuadrar
        ok, frame = cam.read()
        if ok:
            cv2.imshow('Vista previa', frame)
        cv2.waitKey(1)
    ok, img_cap = cam.read()
    cv2.destroyAllWindows()
    cam.release()                        # liberar la camara
    if not ok:
        sys.exit('La camara no ha devuelto ninguna imagen.')
    print('Objeto 1 capturado y camara liberada.')
    gris = cv2.cvtColor(img_cap, cv2.COLOR_BGR2GRAY)
else:
    # Sin camara: objeto de prueba sintetico (solo para practicar)
    print('Aviso: no hay camara. Se usa un objeto de prueba sintetico.')
    gris = np.zeros((480, 640), np.uint8)
    cv2.putText(gris, 'UCLM', (90, 300), cv2.FONT_HERSHEY_SIMPLEX,
                5, 255, 25)

# --- 2. PREPROCESADO DE OBJETOS ---
N = 512   # dimension de trabajo (potencia de 2 para la FFT)

# Objeto 1 (camara): grises, normalizado 0-1 y redimensionado
Obj1 = cv2.resize(gris.astype(float) / 255, (N, N),
                  interpolation=cv2.INTER_AREA)

# Objeto 2: texto virtual "FISICA" (no necesita ninguna toolbox)
Obj2 = np.zeros((N, N), np.uint8)
cv2.putText(Obj2, 'FISICA', (N // 4 - 40, N // 2 + 20),
            cv2.FONT_HERSHEY_SIMPLEX, 2.2, 255, 6)
Obj2 = Obj2.astype(float) / 255

# Visualizar los objetos originales
fig, ax = plt.subplots(1, 2, num='Objetos originales')
ax[0].imshow(Obj1, cmap='gray')
ax[0].set_title('Objeto 1 (camara) -> sera z_1')
ax[1].imshow(Obj2, cmap='gray')
ax[1].set_title('Objeto 2 (virtual) -> sera z_2')
for a in ax:
    a.axis('off')
plt.show(block=False)

# =========================================================================
# TAREA DEL ALUMNO A PARTIR DE AQUI
# Siga las instrucciones del guion de practicas (Procedimiento, Parte 1)
# =========================================================================

# --- 3. PARAMETROS FISICOS (unidades SI) ---
lam = 633e-9     # longitud de onda (laser He-Ne)
dx = 5e-6        # tamano del pixel del sensor (5 micras)
z1 = 0.05        # distancia del Obj1 al sensor (5 cm)
z2 = 0.15        # distancia del Obj2 al sensor (15 cm)

print('\nSISTEMA LISTO.')
print('Complete los Pasos 2, 3 y 4 del guion...')

# --- PASO 2: malla de frecuencias (u, v) ---
# Pista: np.fft.fftfreq(N, d=dx) y np.meshgrid(...)
print('>>> Paso 2: por completar por el alumno.')

# --- PASO 3: holograma sintetico (U_holo) ---
# H1 = ...  (funcion de transferencia con z1)
# H2 = ...  (funcion de transferencia con z2)
# Propagar Obj1 y Obj2 con np.fft.fft2 / np.fft.ifft2 y sumar
print('>>> Paso 3: por completar por el alumno.')

# --- PASO 4: reconstruccion y barrido focal ---
# for z_rec in np.linspace(...):
#     H_rec = ...                  (funcion inversa con z_rec)
#     U_rec = ...                  (propagar U_holo)
#     I = np.abs(U_rec)**2
#     plt.imshow(I); plt.pause(0.05)
print('>>> Paso 4: por completar por el alumno.')
plt.show()

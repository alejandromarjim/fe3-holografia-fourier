# prueba_camara.py  (Fisica Experimental III, holografia y optica de Fourier)
# Version en Python de prueba_camara.m: abre la camara, muestra la
# imagen en vivo 3 s, captura una imagen y libera la camara.
import sys
import time
import cv2
import matplotlib.pyplot as plt

# 1. INICIALIZACION
# En OpenCV las camaras se numeran desde 0
# (0 suele ser la integrada y 1 la USB; en MATLAB eran 1 y 2)
ID_camara = 1
print('Conectando con la camara...')
api = cv2.CAP_DSHOW if sys.platform.startswith('win') else cv2.CAP_ANY
cam = cv2.VideoCapture(ID_camara, api)
if not cam.isOpened():
    sys.exit('No se pudo abrir la camara. Pruebe con ID_camara = 0.')

# 2. ENCUADRE (opcional): video en vivo durante 3 s
print('Encuadra tu objetivo. Capturando en 3 segundos...')
t0 = time.time()
while time.time() - t0 < 3:
    ok, frame = cam.read()
    if ok:
        cv2.imshow('Vista previa', frame)
    cv2.waitKey(1)

# 3. CAPTURA: una unica fotografia (un fotograma)
ok, img = cam.read()
if not ok:
    cam.release()
    sys.exit('La camara no ha devuelto ninguna imagen.')

# 4. VISUALIZACION
cv2.destroyAllWindows()
plt.figure('Prueba de captura')
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))   # OpenCV da BGR
plt.title('Imagen capturada correctamente')
plt.axis('off')

# 5. LIBERAR LA CAMARA (IMPORTANTE)
# Si no se libera, otro programa no podra usarla
cam.release()
print('Camara desconectada y liberada correctamente.')
plt.show()

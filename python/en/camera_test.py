# camera_test.py  (Experimental Physics III, holography and Fourier optics)
# Python version of camera_test.m: opens the camera, shows the live
# image for 3 s, captures one image and releases the camera.
import sys
import time
import cv2
import matplotlib.pyplot as plt

# 1. INITIALISATION
# In OpenCV cameras are numbered from 0
# (0 is usually the built-in camera and 1 the USB one; in MATLAB 1 and 2)
ID_camara = 1
print('Connecting to the camera...')
api = cv2.CAP_DSHOW if sys.platform.startswith('win') else cv2.CAP_ANY
cam = cv2.VideoCapture(ID_camara, api)
if not cam.isOpened():
    sys.exit('The camera could not be opened. Try ID_camara = 0.')

# 2. FRAMING (optional): live video for 3 s
print('Frame your target. Capturing in 3 seconds...')
t0 = time.time()
while time.time() - t0 < 3:
    ok, frame = cam.read()
    if ok:
        cv2.imshow('Preview', frame)
    cv2.waitKey(1)

# 3. CAPTURE: a single photograph (one frame)
ok, img = cam.read()
if not ok:
    cam.release()
    sys.exit('The camera did not return any image.')

# 4. DISPLAY
cv2.destroyAllWindows()
plt.figure('Capture test')
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))   # OpenCV gives BGR
plt.title('Image captured successfully')
plt.axis('off')

# 5. RELEASE THE CAMERA (IMPORTANT)
# If it is not released, no other program can use it
cam.release()
print('Camera disconnected and released correctly.')
plt.show()

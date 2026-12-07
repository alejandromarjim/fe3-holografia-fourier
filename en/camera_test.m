% =========================
% TEST SCRIPT: basic control of the camera
% ==============================

clear; close all; clc;

% 1. INITIALISATION
% Use 'winvideo' and the device ID
% (1 is usually the built-in camera, 2 the USB one)
ID_camara = 2; 
disp('Connecting to the camera...');
cam = videoinput('winvideo', ID_camara);

% Force MATLAB to return the matrix in standard RGB format
cam.ReturnedColorSpace = 'rgb'; 

% 2. FRAMING (optional)
% Open a live video window so that the camera can be aimed
preview(cam);
disp('Frame your target. Capturing in 3 seconds...');
pause(3);

% 3. CAPTURE
% Take a single photograph (one frame as a matrix)
img = getsnapshot(cam);

% 4. DISPLAY
% Close the preview and show the captured still image
closepreview(cam);
figure('Name', 'Capture test');
imshow(img);
title('Image captured successfully');

% 5. CLEAN-UP AND RELEASE OF THE HARDWARE (CRITICAL)
% If you skip this, you will have to restart MATLAB
% to use the camera again
delete(cam);  % Delete the hardware object
clear cam;    % Delete the variable from the Workspace
disp('Camera disconnected and released correctly.');

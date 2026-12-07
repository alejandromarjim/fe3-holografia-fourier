% =========================================================================
% PRACTICA: Optica Computacional
% PARTE 1: Microscopio Holografico Digital (Starter Code)
% =========================================================================

clear; close all; clc;

% --- 1. INICIALIZACION Y CAPTURA DE HARDWARE ---
% Configuracion para camara USB externa (winvideo, ID 2)
% Si usa la integrada, cambie el 2 por un 1.
disp('Conectando a la camara USB (ID 2)...');
try
    cam = videoinput('winvideo', 2);
    cam.ReturnedColorSpace = 'rgb'; % Asegurar formato RGB
    
    % Vista previa para encuadrar el Objeto 1
    preview(cam);
    disp('Coloque el Target A (Texto/Rostro) frente a la camara.');
    disp('Capturando en 5 segundos... Sonria.');
    pause(5);
    
    % Captura y limpieza inmediata de hardware
    img_cap = getsnapshot(cam);
    closepreview(cam);
    delete(cam); clear cam;
    disp('Objeto 1 capturado y camara liberada.');
catch
    error('No se pudo conectar a la camara winvideo ID 2. Revise el ID o el adaptador.');
end

% --- 2. PREPROCESADO DE OBJETOS ---
N = 512; % Dimension de trabajo (potencia de 2 para FFT rapida)

% Procesar Objeto 1 (Camara)
Obj1 = double(rgb2gray(img_cap)) / 255; % Grises y normalizado 0-1
Obj1 = imresize(Obj1, [N, N]);      % Redimensionar

% Crear Objeto 2 (Texto Virtual "FISICA")
% Nota: insertText requiere la Toolbox de Computer Vision. 
% Si no la tiene, cargue una imagen de texto externa.
Obj2 = zeros(N, N);
try
    Obj2 = insertText(Obj2, [N/4, N/2], 'FISICA', 'FontSize', 60, ...
                      'BoxOpacity', 0, 'TextColor', 'white', 'AnchorPoint', 'LeftCenter');
    Obj2 = double(rgb2gray(Obj2));
catch
    disp('Aviso: insertText no disponible. Usando cuadrado blanco como Objeto 2.');
    Obj2(N/2-50:N/2+50, N/4:3*N/4) = 1; % Alternativa si no hay toolbox
end

% Visualizar objetos originales
figure('Name', 'Objetos Originales (Planos de Enfoque)');
subplot(1,2,1); imshow(Obj1); title('Objeto 1 (Camara) -> Sera z_1');
subplot(1,2,2); imshow(Obj2); title('Objeto 2 (Virtual) -> Sera z_2');


% =========================================================================
% TAREA DEL ALUMNO A PARTIR DE AQUI
% Siga las instrucciones del Guion de Practicas (Procedimiento Parte 1)
% =========================================================================

% --- 3. PARAMETROS FISICOS (Unidades SI) ---
lambda = 633e-9;    % Longitud de onda (Laser He-Ne)
dx = 5e-6;          % Tamano del pixel del sensor (5 micras)
z1 = 0.05;          % Distancia de Obj1 al sensor (5 cm)
z2 = 0.15;          % Distancia de Obj2 al sensor (15 cm)

disp(' ');
disp('SISTEMA LISTO.');
disp('Use el Workspace y complete los Pasos 2, 3 y 4 del guion...');

% --- PASO 2: Construccion de la malla de frecuencias (u, v) ---
% df = ...
% [U, V] = meshgrid(...);
disp('>>> Paso 2: Por completar por el alumno.');

% --- PASO 3: Creacion del Holograma Sintetico (U_holo) ---
% H1 = ... (evaluar funcion de transferencia con z1)
% H2 = ... (evaluar funcion de transferencia con z2)
% Propagar Obj1, Propagar Obj2, Sumar -> U_holo
disp('>>> Paso 3: Por completar por el alumno.');

% --- PASO 4: Reconstruccion y Barrido Focal ---
% figure...
% for z_rec = linspace(...)
%   H_rec = ... (evaluar inversa con z_rec)
%   U_rec = ... (propagar U_holo)
%   Intensidad = abs(U_rec).^2
%   imagesc... drawnow...
% end
disp('>>> Paso 4: Por completar por el alumno.');
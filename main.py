import cv2
import numpy as np
import classify_roi as cls
import cvzone
import statistics
import executarModelo as braco

cap = cv2.VideoCapture(0)
hist_cores = []

SCALE = 1.0

while True:
    ret, img = cap.read()
    if not ret:
        break

    H, W = img.shape[:2]

    side = int(min(H, W) * 0.7)
    cx, cy = W // 2, H // 2
    x = cx - side // 2
    y = cy - side // 2
    w, h = side, side


    # desenha bbox só pra visualização
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # --- recorte centrado na bbox ---
    cx = x + w // 2
    cy = y + h // 2
    side = max(1, int(min(w, h) * SCALE))
    half = side // 2

    x1 = max(0, cx - half)
    y1 = max(0, cy - half)
    x2 = min(W, cx + half)
    y2 = min(H, cy + half)

    crop_img = None
    if x2 > x1 and y2 > y1:
        crop_img = img[y1:y2, x1:x2]
        resultado = cls.classificar_imagem(cv2.resize(crop_img,(640,480)))
        hist_cores.append(resultado)
        # print(resultado)
        
        
    # viz: mostra vídeo + recorte (se existir)
    if crop_img is not None and crop_img.size > 0:
        ch, cw = crop_img.shape[:2]
        new_w = max(1, int(cw * (H / max(1, ch))))
        crop_show = cv2.resize(crop_img, (new_w, H))
        cvzone.putTextRect(crop_show,resultado,(30,30),colorR=(255,0,0))
        viz = np.hstack([img, crop_show])
    else:
        viz = img

    if len(hist_cores)>=90:
        moda = statistics.mode(hist_cores)
        if moda == "fundo":
            print('Fundo')
        elif moda=="laranja":
            print('Caixa laranja')
            braco.colocarCaixa(moda)
        elif moda=="branco":
            print('Caixa branca')
            braco.colocarCaixa(moda)
        elif moda=="verde":
            print('Caixa verde')
            braco.colocarCaixa(moda)
        
        hist_cores = []

    cv2.imshow('Imagem + Recorte', viz)

    if cv2.waitKey(1) == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()

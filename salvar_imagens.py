import cv2
import numpy as np
import os
from datetime import datetime

cap = cv2.VideoCapture(0)

USE_DEMO_BBOX = True   # se tiver bbox real, mude para False e defina (x,y,w,h)
SCALE = 1.0            # 1.0 = recorte do tamanho do menor lado da bbox
SAVE_DIR = "recortes"
TARGET_SIZE = (640, 480)

os.makedirs(SAVE_DIR, exist_ok=True)

while True:
    ret, img = cap.read()
    if not ret:
        break

    H, W = img.shape[:2]

    # --- bbox (exemplo) ---
    if USE_DEMO_BBOX:
        side = int(min(H, W) * 0.7)
        cx, cy = W // 2, H // 2
        x = cx - side // 2
        y = cy - side // 2
        w, h = side, side
    else:
        # sua bbox real aqui:
        x, y, w, h = 100, 80, 220, 140

    # desenha bbox (visualização)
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

    # mostra vídeo + recorte (se existir)
    if crop_img is not None and crop_img.size > 0:
        ch, cw = crop_img.shape[:2]
        new_w = max(1, int(cw * (H / max(1, ch))))
        crop_show = cv2.resize(crop_img, (new_w, H))
        viz = np.hstack([img, crop_show])
    else:
        viz = img

    cv2.imshow('Imagem + Recorte (S para salvar 640x480, ESC para sair)', viz)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC
        break
    elif key == ord('s') and crop_img is not None and crop_img.size > 0:
        # redimensiona para 640x480 e salva
        to_save = cv2.resize(crop_img, TARGET_SIZE)  # força 640x480
        fname = datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".jpg"
        path = os.path.join(SAVE_DIR, fname)
        ok = cv2.imwrite(path, to_save)
        if ok:
            print(f"[OK] salvo: {path}")
        else:
            print(f"[ERRO] não foi possível salvar em: {path}")

cap.release()
cv2.destroyAllWindows()

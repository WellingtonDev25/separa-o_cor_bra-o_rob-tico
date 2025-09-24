import cv2
from ultralytics import YOLO
import time

# Carrega o modelo de classifica��o
modeloTipo = YOLO('cls-cores.pt')

def classificar_imagem(crop):
    tipoFinal = ''
    resultados = modeloTipo.predict(crop,verbose=False,conf=0.5)

    for resultado in resultados:
        if resultado.probs is not None:
            top1 = resultado.probs.top1
            score = resultado.probs.top1conf  # confian�a da predi��o
            nomes = resultado.names
            tipoFinal = nomes[top1]

    return tipoFinal
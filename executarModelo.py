import cv2
import servo as serv
import pickle

with open('branco.pkl', 'rb') as f:
    modelo1 = pickle.load(f)
with open('laranja.pkl', 'rb') as f:
    modelo2 = pickle.load(f)
with open('verde.pkl', 'rb') as f:
    modelo3 = pickle.load(f)


def colocarCaixa(cor):

    if cor == "branco":
        print('Executando Modelo 1')
        for cord in modelo1:
            base,hori,vert,garra = cord[0],cord[1],cord[2],cord[3]
            serv.mover(base, hori, vert, garra)

    elif cor == "laranja":
        print('Executando Modelo 2')
        for cord in modelo2:
            base,hori,vert,garra = cord[0],cord[1],cord[2],cord[3]
            serv.mover(base, hori, vert, garra)

    elif cor == "verde":
        print('Executando Modelo 3')
        for cord in modelo3:
            base,hori,vert,garra = cord[0],cord[1],cord[2],cord[3]
            serv.mover(base, hori, vert, garra)

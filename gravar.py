import cv2
import servo as serv
import pickle


def nothing(x):
    pass

cv2.namedWindow('controls')

cv2.createTrackbar('Base', 'controls', 100, 180, nothing)
cv2.createTrackbar('Horizontal', 'controls', 37, 180, nothing)
cv2.createTrackbar('Vertical', 'controls',  37, 180, nothing)
cv2.createTrackbar('Garra', 'controls',  0, 180, nothing)

gravar = True
movimentos = []

while True:
    # returns current position/value of trackbar
    base = int(cv2.getTrackbarPos('Base', 'controls'))
    hori = int(cv2.getTrackbarPos('Horizontal', 'controls'))
    vert = int(cv2.getTrackbarPos('Vertical', 'controls'))
    garra = int(cv2.getTrackbarPos('Garra', 'controls'))

    serv.mover(base,hori,vert,garra)
    if gravar:
        movimentos.append([base,hori,vert,garra])

    k = cv2.waitKey(1) & 0xFF
    print(gravar)
    if k==ord('i'):
        gravar = True

    if  k==ord('b'):
        serv.mover(100, 37, 37, 0)
        movimentos.append([100, 0, 103, 0])
        break

if gravar:
    with open('novo_verde.pkl', 'wb') as file:
        pickle.dump(movimentos, file)

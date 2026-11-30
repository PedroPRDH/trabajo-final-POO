#!/usr/bin/env python3
"""Rehace con el motor propio (motor_personajes.py) los diez personajes originales del juego, para que todo el elenco
tenga la misma estética. Los sprites originales quedan guardados en tools/sprites_originales/ como referencia.

Uso:
  python3 tools/originales_rehechos.py --hoja      # solo hoja de comparación en /tmp/claude-0/hoja_orig.png
  python3 tools/originales_rehechos.py --escribir  # además reemplaza ing_*, foto_carnet_* en docs/img/
(Las huellas no se tocan: no son personajes.)
"""
import sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from motor_personajes import (Lienzo, hexa, mez, CX, CIAN, cuerpo_humano, brazo, cabeza_humana, a_altura, DESTINO, guardar_hoja)

CAJA_BUSTO = (CX - 46, 0, CX + 46, 100)
CAJA_CARNET = (CX - 27, 0, CX + 27, 66)
ORO = hexa('e0a838')
CUERO = hexa('6a4128')


def baston(l, x, y0, y1, color='7a5232', orbe=None, torcido=False):
    c = hexa(color)
    l.capsula(x, y0, x + (1 if torcido else .5), y1, 1.9, 1.9, c, mat='cuero')
    if torcido:
        for k in range(6):
            yy = y0 + 4 + k * 9
            l.linea([(x - 2, yy), (x + 2.5, yy + 4)], mez(c, (255, 255, 255), .25), 1)
        l.elipse(x - 2.2, y0 + 2, 3.4, 3.4, c, mat='cuero', R=2.6)
    if orbe is not None:
        l.elipse(x, y0 - 2, 5, 5, mez(hexa('6a4128'), (255, 255, 255), .1), mat='cuero', R=3)
        l.luz(x, y0 - 3, 5.4, orbe)


def barba(l, color, largo, ancho=11, y0=30, mat='pelo'):
    c = hexa(color) if isinstance(color, str) else color
    l.poly([(CX - ancho, y0), (CX - ancho + 2, y0 + 8), (CX - ancho + 1, y0 + 8 + largo * .5), (CX - 4, y0 + largo + 6), (CX, y0 + largo + 9),
            (CX + 4, y0 + largo + 6), (CX + ancho - 1, y0 + 8 + largo * .5), (CX + ancho - 2, y0 + 8), (CX + ancho, y0)], c, mat=mat, R=7)
    l.poly([(CX - 6, y0 + 7), (CX, y0 + 5), (CX + 6, y0 + 7), (CX + 4, y0 + 10), (CX, y0 + 8.5), (CX - 4, y0 + 10)], mez(c, (255, 255, 255), .12), mat=mat, R=2)
    for k in (-1, 1):
        l.linea([(CX + k * 4, y0 + 11), (CX + k * 3, y0 + largo + 2)], mez(c, (0, 0, 0), .3), 1)


def pliegues(l, x0, y0, x1, y1, color, n=7, inclina=3):
    """Pliegues verticales de tela: una línea oscura con su vecina clara, como en los originales."""
    c = hexa(color) if isinstance(color, str) else color
    for k in range(n):
        x = x0 + (x1 - x0) * (k + .5) / n
        l.linea([(x, y0), (x + inclina * (1 if k % 2 else -1), (y0 + y1) / 2), (x + inclina * .4, y1)], mez(c, (0, 0, 0), .42), 1)
        l.linea([(x + 1.6, y0 + 2), (x + 1.6 + inclina * .4, (y0 + y1) / 2), (x + 2, y1 - 2)], mez(c, (255, 255, 255), .16), 1)


def remaches(l, y, x0, x1, paso=4, color='c8ced8'):
    x = x0
    while x <= x1:
        l.elipse(x, y, .8, .8, hexa(color), sombra=False); x += paso


def cinturon(l, y, ancho, hebilla=ORO, color=CUERO, bolsa=True):
    l.rect(CX - ancho, y, CX + ancho, y + 6, color, mat='cuero', perfil='bisel')
    l.rect(CX - 4, y - .5, CX + 4, y + 6.5, hebilla, mat='metal', perfil='bisel'); l.rect(CX - 2, y + 1.5, CX + 2, y + 4.5, mez(color, (0, 0, 0), .5), perfil='bisel', sombra=False)
    if bolsa:
        l.rect(CX + 9, y + 4, CX + 17, y + 15, mez(color, (255, 255, 255), .1), r=1, mat='cuero', R=3)
        l.rect(CX + 9, y + 4, CX + 17, y + 7, mez(color, (0, 0, 0), .3), perfil='bisel', sombra=False)


# ----------------------------------------------------------------------------------------------- caballero
def caballero():
    l = Lienzo(41)
    acero, osc = hexa('7d8591'), hexa('454b57')
    tab = hexa('2a4a80')
    cuerpo_humano(l, acero, hexa('2a2e36'), hexa('3a404c'))
    l.poly([(CX - 15, 80), (CX + 15, 80), (CX + 17, 122), (CX - 17, 122)], tab, R=9)
    l.rect(CX - 2, 82, CX + 2, 122, ORO, perfil='bisel', R=1)
    for sg in (-1, 1):
        l.capsula(CX + sg * 8, 84, CX + sg * 8.5, 114, 6.8, 5.6, acero, mat='metal')
        l.linea([(CX + sg * 8, 90), (CX + sg * 8, 110)], CIAN, 1, emis=CIAN * .8)
        l.elipse(CX + sg * 8.5, 100, 6.5, 5, osc, mat='metal', R=3); l.luz(CX + sg * 8.5, 100, 3, CIAN)
    A = 21
    l.poly([(CX - 15, 70), (CX + 15, 70), (CX + 13, 86), (CX - 13, 86)], hexa('2a2e36'), mat='malla', R=4)
    l.poly([(CX - A, 44), (CX + A, 44), (CX + A - 3, 74), (CX - A + 3, 74)], acero, mat='metal', R=12)
    for yy in (58, 66): l.linea([(CX - A + 3, yy), (CX + A - 3, yy)], osc, 1)
    remaches(l, 50, CX - 16, CX + 16, 4); remaches(l, 72, CX - 14, CX + 14, 4)
    cinturon(l, 78, 20, bolsa=False)
    l.elipse(CX, 58, 8.5, 8.5, osc, mat='metal', R=5); l.luz(CX, 58, 6.2, CIAN)
    l.elipse(CX, 58, 2.4, 2.4, np.array([230., 250., 255.]), emis=np.array([230., 250., 255.]), sombra=False)
    for sg in (-1, 1):
        l.capsula(CX + sg * 25, 52, CX + sg * 29, 76, 6.5, 5.5, hexa('2a2e36'), mat='malla')
        l.capsula(CX + sg * 29, 70, CX + sg * 31, 88, 5.6, 5.6, acero, mat='metal')
        l.linea([(CX + sg * 31, 70), (CX + sg * 31, 86)], CIAN, 1, emis=CIAN * .9)
        l.elipse(CX + sg * 29, 68, 5, 5, osc, mat='metal', R=3); l.luz(CX + sg * 29, 68, 3, CIAN)
        l.elipse(CX + sg * 31, 93, 6.4, 6.8, hexa('4a505c'), mat='metal', R=4)
        for t in (-3, 0, 3): l.linea([(CX + sg * 31 + t, 95), (CX + sg * 31 + t, 99)], hexa('1a1c22'), 1)
        l.poly([(CX + sg * 9, 42), (CX + sg * 27, 38), (CX + sg * 34, 52), (CX + sg * 30, 62), (CX + sg * 16, 52)], acero, mat='metal', R=9)
        l.linea([(CX + sg * 12, 46), (CX + sg * 29, 42)], osc, 1)
        l.luz(CX + sg * 27, 53, 3.6, CIAN)
        for yy in (44, 50): l.elipse(CX + sg * 24, yy, .8, .8, hexa('c8ced8'), sombra=False)
    l.capsula(CX + 33, 84, CX + 38, 112, 1.5, 1.5, hexa('d8e4f0'), mat='metal')     # espada al costado, apenas visible
    l.poly([(CX - 11, 38), (CX + 11, 38), (CX + 13, 48), (CX - 13, 48)], osc, mat='metal', R=5)
    l.elipse(CX, 24, 14.5, 17, acero, mat='metal', R=10)
    l.rect(CX - 1.5, 5, CX + 1.5, 20, osc, perfil='bisel', R=1)
    l.rect(CX - 11, 20, CX + 11, 26, hexa('10141c'), perfil='bisel', sombra=False)
    l.rect(CX - 11, 20, CX + 11, 22, CIAN, emis=CIAN * .8, sombra=False)
    l.rect(CX - 3, 20, CX + 3, 40, hexa('10141c'), perfil='bisel', sombra=False)
    l.rect(CX - 1, 24, CX + 1, 36, CIAN, emis=CIAN * .6, sombra=False)
    for sg in (-1, 1):
        l.elipse(CX + sg * 14, 28, 3, 4, osc, mat='metal', R=2); l.luz(CX + sg * 14, 28, 1.6, CIAN)
    return l


# ----------------------------------------------------------------------------------------------- vikingo
def vikingo():
    l = Lienzo(42)
    piel, pelo = hexa('d8a07a'), hexa('4a2e1c')
    cuerpo_humano(l, piel, hexa('5a4a3a'), hexa('3a2a20'))
    A = 19
    # brazos con brazales de metal y luz cian
    for sg in (-1, 1):
        brazo(l, sg, (CX + sg * (A + 1), 48), (CX + sg * (A + 5), 64), (CX + sg * (A + 4), 80), 6.4, 5.4, hexa('5a4a3a'), piel=piel, r_mano=6.4)
        l.capsula(CX + sg * (A + 5), 66, CX + sg * (A + 4), 78, 5.6, 5.4, hexa('8a929e'), mat='metal')
        l.luz(CX + sg * (A + 5), 66, 2.4, CIAN)
    # torso de cuero con capa roja y cuello de piel
    l.poly([(CX - A, 44), (CX + A, 44), (CX + A - 1, 84), (CX - A + 1, 84)], hexa('7a5a3a'), mat='cuero', R=10)
    l.poly([(CX - 13, 46), (CX + 13, 46), (CX + 9, 76), (CX, 84), (CX - 9, 76)], hexa('b0302a'), R=7)
    l.elipse(CX, 62, 6.5, 6.5, hexa('d8d0c0'), mat='metal', R=4); l.luz(CX, 62, 3, hexa('e0a838'))
    for sg in (-1, 1): l.elipse(CX + sg * 11, 49, 3.2, 3.2, ORO, mat='metal', R=2.4, sombra=False)
    cinturon(l, 78, 19, bolsa=True)
    # cuello de piel (pelo largo alrededor de los hombros)
    l.elipse(CX, 45, 21, 7, hexa('b89a6a'), mat='pelo', R=5)
    for k in range(-5, 6):
        l.poly([(CX + k * 4 - 2, 44), (CX + k * 4 + 2, 44), (CX + k * 4, 52 + (k % 2) * 3)], mez(hexa('b89a6a'), (255, 255, 255), .12 * (k % 2)), mat='pelo', R=1.6)
    # espada en la cintura (lado izquierdo)
    l.capsula(CX - 28, 86, CX - 33, 106, 1.8, 1.8, hexa('c8d4e0'), mat='metal')
    l.rect(CX - 33, 82, CX - 22, 86, ORO, mat='metal', perfil='bisel')
    # escudo rojo con emblema alado, sostenido a la derecha
    l.poly([(CX + 18, 48), (CX + 46, 48), (CX + 47, 74), (CX + 32, 100), (CX + 17, 74)], hexa('b0302a'), mat='metal', R=8)
    l.poly([(CX + 20, 51), (CX + 44, 51), (CX + 45, 73), (CX + 32, 96), (CX + 19, 73)], hexa('a02a24'), R=4, textura=.3)
    l.poly([(CX + 32, 56), (CX + 33.5, 62), (CX + 41, 60), (CX + 36, 68), (CX + 33.5, 66), (CX + 33.5, 84), (CX + 30.5, 84), (CX + 30.5, 66), (CX + 28, 68), (CX + 23, 60), (CX + 30.5, 62)], hexa('f0e8d8'), mat='metal', R=2)
    l.elipse(CX + 32, 70, 3, 3, ORO, mat='metal', R=2, sombra=False)
    l.linea([(CX + 18, 48), (CX + 46, 48), (CX + 47, 74), (CX + 32, 100), (CX + 17, 74), (CX + 18, 48)], hexa('c8ced8'), 1)
    for (x, y) in ((22, 55), (42, 55), (21, 70), (43, 70)): l.elipse(CX + x, y, .9, .9, hexa('e8ecf0'), sombra=False)
    # cabeza barbuda
    cabeza_humana(l, piel, ojos=(70, 110, 130), sombra_ojos=False)
    l.poly([(CX - 14, 24), (CX - 13, 11), (CX - 4, 6), (CX + 6, 7), (CX + 14, 12), (CX + 14, 24), (CX + 11, 18), (CX + 2, 14), (CX - 9, 17)], pelo, mat='pelo', R=6)
    for k in range(5): l.linea([(CX - 12 + k * 6, 12 + k % 2), (CX - 9 + k * 6, 17)], mez(pelo, (255, 255, 255), .22), 1)
    remaches(l, 83, CX - 17, CX + 17, 5, 'e0a838')
    pliegues(l, CX - 16, 50, CX - 8, 76, hexa('7a5a3a'), 2, 2)
    barba(l, '4a2e1c', 12, ancho=12)
    l.pintar(l.m_rect(int(CX - 3), 36, int(CX + 3), 38), mez(pelo, (110, 30, 30), .5))
    return l


# ----------------------------------------------------------------------------------------------- viajero
def _viajero(rojo=True, caja=False, tunica='6b5f35', semilla=43):
    l = Lienzo(semilla)
    capa, capa2 = hexa(tunica), mez(hexa(tunica), (0, 0, 0), .3)
    cuero = hexa('5a3a24')
    # mochila detrás con petate
    l.rect(CX - 22, 40, CX + 22, 96, mez(cuero, (255, 255, 255), .05), r=4, mat='cuero', R=7)
    if caja:
        l.rect(CX - 16, 22, CX + 16, 52, hexa('b09468'), r=1, mat='cuero', R=4)
        l.linea([(CX - 16, 36), (CX + 16, 36)], hexa('8a6e44'), 1)
    if rojo:
        l.capsula(CX - 21, 34, CX + 21, 34, 6.5, 6.5, hexa('b0302a'), mat='tela')
        l.elipse(CX + 21, 34, 2.5, 6.5, hexa('8a1f1a'), sombra=False)
        for k in (-14, -3, 8, 16): l.linea([(CX + k, 28), (CX + k, 40)], hexa('7a1c18'), 1)
    cuerpo_humano(l, capa, mez(capa, (0, 0, 0), .35), hexa('3a2a20'))
    # capa: cuerpo ancho que baja hasta las rodillas, harapienta
    l.poly([(CX - 22, 44), (CX + 22, 44), (CX + 28, 108), (CX + 18, 104), (CX + 12, 110), (CX + 2, 105), (CX - 8, 111), (CX - 17, 105), (CX - 28, 108)], capa, R=12)
    l.poly([(CX - 3, 56), (CX + 3, 56), (CX + 6, 108), (CX - 6, 108)], capa2, R=4, textura=.5)
    for sg in (-1, 1):
        l.capsula(CX + sg * 23, 52, CX + sg * 27, 72, 7, 6, capa, mat='tela')
    pliegues(l, CX - 26, 56, CX + 26, 106, capa, 9, 3)
    # bandolera y cinturón
    l.poly([(CX - 16, 44), (CX - 10, 44), (CX + 18, 92), (CX + 12, 92)], cuero, mat='cuero', perfil='bisel')
    cinturon(l, 80, 19, bolsa=True)
    # pergaminos al cinto
    for k, c in enumerate(('e8dcb0', 'd8c890')):
        l.capsula(CX - 18 + k * 5, 86, CX - 17 + k * 5, 102, 2.4, 2.4, hexa(c), mat='tela')
        l.linea([(CX - 18 + k * 5, 90), (CX - 18 + k * 5, 92)], hexa('8a2f2f'), 1)
    # capucha y cara oculta
    l.elipse(CX, 28, 17, 21, capa, R=10)
    l.poly([(CX - 15, 38), (CX - 11, 54), (CX + 11, 54), (CX + 15, 38), (CX + 9, 44), (CX - 9, 44)], mez(capa, (255, 255, 255), .08), R=6)
    l.elipse(CX, 29, 10.5, 12, hexa('15110d'), R=8, sombra=False)
    l.elipse(CX, 31, 8.4, 9.4, hexa('b0845a'), mat='piel', R=5, sombra=False)
    l.pintar(l.m_rect(CX - 10, 22, CX + 10, 29), hexa('15110d'))      # sombra de la capucha sobre los ojos
    for sg in (-1, 1): l.elipse(CX + sg * 4.2, 30, 1.1, .8, hexa('e8e0c8'), sombra=False)
    l.poly([(CX - 8, 36), (CX + 8, 36), (CX + 6, 44), (CX, 46), (CX - 6, 44)], hexa('3a2a1c'), mat='pelo', R=4)       # barba
    l.poly([(CX - 12, 40), (CX + 12, 40), (CX + 14, 52), (CX, 56), (CX - 14, 52)], mez(capa, (255, 255, 255), .18), R=5)  # bufanda alta
    # bastón torcido a la izquierda y linterna a la derecha
    baston(l, CX - 31, 22, 112, torcido=True)
    for sg in (-1,): l.elipse(CX - 31, 90, 6, 6, hexa('b0845a'), mat='piel', R=4)
    l.capsula(CX + 33, 80, CX + 33, 94, .8, .8, hexa('7a828e'), mat='metal')
    l.rect(CX + 28, 94, CX + 38, 108, hexa('4a505c'), r=1, mat='metal', R=3)
    l.rect(CX + 30, 96, CX + 36, 106, hexa('ffcf6a'), emis=np.array([255., 190., 80.]) * .8, sombra=False)
    l.elipse(CX + 33, 86, 6, 6, hexa('b0845a'), mat='piel', R=4)
    return l


def viajero(): return _viajero(True, False, '6b5f35', 43)
def viajero2(): return _viajero(True, False, '5a6a3a', 44)
def viajero_pobre():
    l = _viajero(True, True, '7a6a4a', 45)
    # remiendos
    for (x, y) in ((CX - 12, 70), (CX + 14, 88)): l.rect(x, y, x + 7, y + 6, hexa('8a5a3a'), mat='tela', perfil='bisel', sombra=False)
    l.elipse(CX + 33, 100, 2, 2, hexa('ff4a3a'), emis=np.array([255., 60., 40.]) * .8, sombra=False)
    return l


# ----------------------------------------------------------------------------------------------- magos
def _manga(l, sg, color, puno):
    l.poly([(CX + sg * 18, 46), (CX + sg * 26, 52), (CX + sg * 36, 84), (CX + sg * 24, 88), (CX + sg * 20, 66)], color, R=7)
    l.rect(CX + sg * 30 - 6, 82, CX + sg * 30 + 6, 87, puno, mat='metal', perfil='bisel')


def mago_clan_4():
    l = Lienzo(44)
    tunica, borde = hexa('2c4a86'), hexa('e0a838')
    cuerpo_humano(l, hexa('d8a07a'), hexa('1c2a4a'), hexa('3a2a20'))
    l.poly([(CX - 19, 44), (CX + 19, 44), (CX + 25, 112), (CX - 25, 112)], tunica, R=12)
    l.rect(CX - 2, 50, CX + 2, 112, borde, perfil='bisel', R=1)
    for (x, y) in ((CX - 12, 70), (CX + 11, 62), (CX - 14, 94), (CX + 13, 100)):
        l.poly([(x, y - 3), (x + 1, y), (x + 3.5, y), (x + 1.4, y + 1.8), (x + 2.4, y + 4.4), (x, y + 2.8), (x - 2.4, y + 4.4), (x - 1.4, y + 1.8), (x - 3.5, y), (x - 1, y)], borde, mat='metal', sombra=False)
    l.elipse(CX - 14, 84, 4, 4, hexa('f0d890'), emis=np.array([240., 200., 100.]) * .35, sombra=False); l.elipse(CX - 12.2, 83, 3.4, 3.4, tunica, sombra=False)
    for sg in (-1, 1): _manga(l, sg, mez(tunica, (255, 255, 255), .05), borde)
    for sg in (-1, 1): l.elipse(CX + sg * 31, 93, 5.6, 6, hexa('d8a07a'), mat='piel', R=4)
    cinturon(l, 76, 20, bolsa=True)
    l.rect(CX - 20, 78, CX - 12, 88, hexa('6a4128'), r=1, mat='cuero', R=3)
    # barba larga y blanca
    pelo = hexa('e8e4dc')
    cabeza_humana(l, hexa('d8a07a'), ojos=(70, 110, 170), cejas=hexa('d8d4cc'), sombra_ojos=False)
    pliegues(l, CX - 22, 90, CX + 22, 112, tunica, 8, 3)
    pliegues(l, CX - 17, 50, CX - 4, 80, tunica, 3, 2); pliegues(l, CX + 4, 50, CX + 17, 80, tunica, 3, 2)
    barba(l, pelo, 30, ancho=12.5)
    l.poly([(CX - 14, 30), (CX - 14, 40), (CX - 10, 36)], pelo, mat='pelo', R=2); l.poly([(CX + 14, 30), (CX + 14, 40), (CX + 10, 36)], pelo, mat='pelo', R=2)
    # sombrero puntiagudo con ala y ficha dorada
    sombrero = hexa('2c4a86')
    l.elipse(CX, 17, 25, 5.4, sombrero, R=4)
    l.poly([(CX - 14, 17), (CX - 10, 9), (CX - 3, 4), (CX + 5, 1.5), (CX + 11, 3.5), (CX + 8, 6), (CX + 10, 9), (CX + 14, 17)], sombrero, R=6)
    l.rect(CX - 13, 12, CX + 13, 16, ORO, mat='metal', perfil='bisel', R=1)
    l.rect(CX - 3, 11.5, CX + 3, 16.5, hexa('5a3a18'), mat='metal', sombra=False)
    # bastón con orbe azul
    baston(l, CX - 34, 24, 110, orbe=hexa('4aa8ff'), torcido=True)
    l.elipse(CX - 34, 90, 5.6, 6, hexa('d8a07a'), mat='piel', R=4)
    return l


def mago_clan_2():
    l = Lienzo(45)
    piel = hexa('c98e5e')
    verde, verde2, borde = hexa('2f6a34'), hexa('1d4a24'), hexa('e0b848')
    cuerpo_humano(l, piel, hexa('1d3a20'), hexa('3a2a20'))
    l.poly([(CX - 21, 44), (CX + 21, 44), (CX + 26, 112), (CX - 26, 112)], verde, R=12)
    for sg in (-1, 1): _manga(l, sg, verde, borde)
    for sg in (-1, 1): l.elipse(CX + sg * 31, 93, 5.6, 6, piel, mat='piel', R=4)
    # solapas y panel central con hoja luminosa
    l.poly([(CX - 21, 44), (CX - 6, 44), (CX - 2, 112), (CX - 26, 112)], verde2, R=6, textura=.4)
    l.poly([(CX + 21, 44), (CX + 6, 44), (CX + 2, 112), (CX + 26, 112)], verde2, R=6, textura=.4)
    l.poly([(CX, 52), (CX + 5, 58), (CX + 9, 56), (CX + 6, 62), (CX + 12, 64), (CX + 5, 66), (CX + 8, 72), (CX + 1, 69), (CX, 76), (CX - 1, 69), (CX - 8, 72), (CX - 5, 66), (CX - 12, 64), (CX - 6, 62), (CX - 9, 56), (CX - 5, 58)], hexa('3ad04a'), emis=np.array([70., 230., 90.]) * .75, sombra=False)
    for (x, y) in ((CX - 9, 48), (CX + 9, 48)): l.elipse(x, y, 3.2, 3.2, borde, mat='metal', R=2.4, sombra=False)
    l.linea([(CX - 9, 49), (CX + 9, 49)], borde, 1)
    l.rect(CX - 12, 40, CX + 12, 48, verde2, r=2, R=4)           # cuello alto
    cinturon(l, 80, 21, bolsa=False)
    l.rect(CX - 22, 82, CX - 15, 94, hexa('6a4128'), r=1, mat='cuero', R=3)
    cabeza_humana(l, piel, ojos=(60, 120, 90), sombra_ojos=False)
    pliegues(l, CX - 22, 88, CX + 22, 112, verde, 8, 3)
    pelo = hexa('6a4a2a')
    l.poly([(CX - 14, 24), (CX - 13, 9), (CX - 4, 3), (CX + 6, 3), (CX + 14, 9), (CX + 14, 24), (CX + 11, 16), (CX + 2, 10), (CX - 9, 14)], pelo, mat='pelo', R=6)
    barba(l, '5a3a20', 8, ancho=11.5)
    # tocado dorado
    l.rect(CX - 12, 12, CX + 12, 15, borde, mat='metal', perfil='bisel', R=1)
    return l


def mago_clan_3():
    l = Lienzo(46)
    piel = hexa('d8b090')
    mor, mor2, borde = hexa('3a2a68'), hexa('241a48'), hexa('8a6ad0')
    cuerpo_humano(l, piel, hexa('1c1438'), hexa('2a2030'))
    l.poly([(CX - 20, 44), (CX + 20, 44), (CX + 25, 112), (CX - 25, 112)], mor, R=12)
    l.rect(CX - 2, 56, CX + 2, 112, borde, perfil='bisel', R=1)
    for sg in (-1, 1): _manga(l, sg, mor2, hexa('5a6a7a'))
    for sg in (-1, 1): l.elipse(CX + sg * 31, 93, 5.6, 6, piel, mat='piel', R=4)
    # piezas de armadura con luz cian
    for sg in (-1, 1):
        l.poly([(CX + sg * 11, 42), (CX + sg * 26, 40), (CX + sg * 31, 52), (CX + sg * 22, 58), (CX + sg * 13, 50)], hexa('5a6a7a'), mat='metal', R=7)
        l.luz(CX + sg * 24, 50, 3, CIAN)
        l.rect(CX + sg * 30 - 4, 66, CX + sg * 30 + 4, 76, hexa('4a5a6a'), mat='metal', perfil='bisel'); l.luz(CX + sg * 30, 71, 2.4, CIAN)
    l.rect(CX - 8, 62, CX + 8, 74, hexa('4a5a6a'), r=2, mat='metal', R=4); l.luz(CX, 68, 4, CIAN)
    cinturon(l, 80, 20, bolsa=True)
    # barba, capucha y monóculo cian
    pliegues(l, CX - 22, 88, CX + 22, 112, mor, 8, 3)
    cabeza_humana(l, piel, ojos=(70, 110, 170), cejas=hexa('d0ccc4'), sombra_ojos=False)
    barba(l, 'd8d4cc', 24, ancho=12)
    l.elipse(CX, 28, 17, 21, mor2, R=10)
    l.poly([(CX - 15, 38), (CX - 11, 56), (CX + 11, 56), (CX + 15, 38), (CX + 9, 44), (CX - 9, 44)], mor, R=6)
    l.elipse(CX, 28.5, 10.8, 12.4, hexa('151030'), R=8, sombra=False)
    l.elipse(CX, 30, 9, 10.4, piel, mat='piel', R=5, sombra=False)
    l.pintar(l.m_rect(CX - 10, 20, CX + 10, 25), hexa('151030'))
    barba(l, 'd8d4cc', 22, ancho=9, y0=33)
    l.elipse(CX - 4.5, 28, 3.6, 3.2, hexa('e8f0f4'), sombra=False); l.elipse(CX - 4.5, 28, 1.5, 1.5, hexa('3a7ad0'), sombra=False)
    l.elipse(CX + 4.5, 28, 3.6, 3.2, hexa('e8f0f4'), sombra=False); l.elipse(CX + 4.5, 28, 1.5, 1.5, hexa('3a7ad0'), sombra=False)
    l.linea([(CX - 8.5, 25), (CX - .5, 25), (CX - .5, 31.5), (CX - 8.5, 31.5), (CX - 8.5, 25)], CIAN, 1, emis=CIAN * .9)     # monóculo
    l.elipse(CX, 11, 2, 2, borde, mat='metal', sombra=False)
    baston(l, CX - 34, 24, 110, orbe=hexa('4aa8ff'))
    l.elipse(CX - 34, 90, 5.6, 6, piel, mat='piel', R=4)
    return l


# ----------------------------------------------------------------------------------------------- astronauta
def astronauta():
    l = Lienzo(47)
    blanco, gris, sombra = hexa('e6e8ec'), hexa('7a828e'), hexa('b0b6c0')
    # mochilas (cilindros) detrás
    for sg in (-1, 1):
        l.rect(CX + sg * 24 - 6, 20, CX + sg * 24 + 6, 62, hexa('a0a8b4'), r=3, mat='metal', R=7)
        l.rect(CX + sg * 24 - 6, 20, CX + sg * 24 + 6, 25, hexa('c8ced8'), perfil='bisel', mat='metal'); l.rect(CX + sg * 24 - 6, 56, CX + sg * 24 + 6, 62, gris, perfil='bisel', mat='metal')
    cuerpo_humano(l, blanco, blanco, hexa('4a505c'))
    for sg in (-1, 1):
        l.capsula(CX + sg * 9, 84, CX + sg * 9, 112, 8.2, 7, blanco)
        l.rect(CX + sg * 9 - 8, 98, CX + sg * 9 + 8, 102, gris, perfil='bisel', mat='metal')
    # torso voluminoso
    l.poly([(CX - 21, 46), (CX + 21, 46), (CX + 22, 84), (CX - 22, 84)], blanco, R=13)
    l.rect(CX - 22, 80, CX + 22, 86, gris, mat='metal', perfil='bisel')
    l.rect(CX - 11, 56, CX + 11, 72, hexa('8a929e'), r=2, mat='metal', R=4)
    for i in range(3):
        for j in range(2): l.rect(CX - 9 + i * 6.4, 58 + j * 6.4, CX - 5 + i * 6.4, 62 + j * 6.4, hexa('2a2e36'), perfil='bisel', sombra=False)
    l.elipse(CX - 8, 68.5, 1, 1, hexa('ff5a4a'), emis=np.array([255., 80., 60.]) * .8, sombra=False); l.elipse(CX + 8, 68.5, 1, 1, hexa('5ae2ff'), emis=CIAN * .8, sombra=False)
    pliegues(l, CX - 20, 48, CX + 20, 84, blanco, 5, 1)
    remaches(l, 48, CX - 18, CX + 18, 4, 'a0a8b4')
    # mangueras cian
    for sg in (-1, 1):
        l.linea([(CX + sg * 9, 54), (CX + sg * 15, 60), (CX + sg * 18, 70), (CX + sg * 24, 70)], CIAN, 2, emis=CIAN * .85)
        l.elipse(CX + sg * 9, 54, 2.2, 2.2, CIAN, mat='metal', emis=CIAN * .6, sombra=False)
    # brazos con parches
    for sg in (-1, 1):
        l.capsula(CX + sg * 26, 52, CX + sg * 29, 72, 8, 7, blanco)
        l.capsula(CX + sg * 29, 72, CX + sg * 30, 90, 7, 6.2, blanco)
        l.rect(CX + sg * 30 - 7, 78, CX + sg * 30 + 7, 82, gris, perfil='bisel', mat='metal')
        l.elipse(CX + sg * 30, 95, 6.4, 6.4, hexa('5a606c'), mat='cuero', R=4)
    l.rect(CX + 18, 48, CX + 29, 56, hexa('2a4a9a'), r=1, R=2); l.rect(CX + 18, 48, CX + 29, 50, hexa('d8d8e0'), sombra=False)
    l.rect(CX - 29, 48, CX - 18, 56, hexa('b0302a'), r=1, R=2); l.linea([(CX - 29, 50), (CX - 18, 50)], hexa('e8e8f0'), 1)
    # casco con visor dorado y reflejo
    l.elipse(CX, 25, 19, 20, blanco, mat='metal', R=12)
    l.elipse(CX, 26, 14.5, 14.5, hexa('c89a3a'), mat='cristal', R=7, emis=np.array([120., 80., 20.]) * .35, sombra=False)
    l.pintar(l.m_elipse(CX, 28, 12.5, 11), hexa('1c1a2a'))
    l.elipse(CX + 5, 29, 4.4, 4.4, hexa('3a82d8'), sombra=False); l.elipse(CX + 3.8, 28, 2, 1.4, hexa('e8f0f4'), sombra=False)
    l.pintar(l.m_poly([(CX - 12, 20), (CX - 5, 17), (CX - 9, 27), (CX - 12, 29)]), hexa('f0d890'), .6)
    l.rect(CX - 19, 40, CX + 19, 45, gris, r=2, mat='metal', perfil='bisel')
    return l


# ----------------------------------------------------------------------------------------------- alien rosa y su disfraz
def alien():
    l = Lienzo(48)
    rosa, rosa2 = hexa('e0509a'), hexa('b83a80')
    # piernas y brazos finos
    for sg in (-1, 1):
        l.capsula(CX + sg * 7, 80, CX + sg * 9, 112, 4.6, 3.6, rosa2)
        l.elipse(CX + sg * 10, 118, 7, 4, rosa2, R=3)
        l.capsula(CX + sg * 16, 52, CX + sg * 24, 70, 3.8, 3.2, rosa)
        l.capsula(CX + sg * 24, 70, CX + sg * 27, 92, 3.2, 2.8, rosa)
        l.elipse(CX + sg * 27.5, 96, 4, 4.4, rosa2, R=3)
        l.rect(CX + sg * 24 - 3, 66, CX + sg * 24 + 3, 71, hexa('3a82d8'), mat='metal', perfil='bisel'); l.luz(CX + sg * 24, 68.5, 1.4, CIAN)
    # mochila y torso
    for sg in (-1, 1): l.linea([(CX + sg * 8, 46), (CX + sg * 12, 70)], hexa('4a505c'), 2)
    l.poly([(CX - 13, 46), (CX + 13, 46), (CX + 10, 84), (CX - 10, 84)], rosa, R=9)
    l.rect(CX - 11, 76, CX + 11, 83, hexa('6a4128'), mat='cuero', perfil='bisel'); l.rect(CX - 5, 74, CX + 5, 85, ORO, mat='metal', perfil='bisel')
    l.rect(CX - 7, 58, CX + 7, 72, hexa('3a82d8'), r=2, mat='metal', R=4); l.luz(CX, 65, 4.6, CIAN)
    for sg in (-1, 1): l.elipse(CX + sg * 13, 47, 3.4, 3.4, hexa('3a82d8'), mat='metal', R=2.4); l.luz(CX + sg * 13, 47, 1.6, CIAN)
    # cabeza grande con antenas y ojos negros
    for sg in (-1, 1):
        l.capsula(CX + sg * 7, 14, CX + sg * 12, 5, 1.1, .9, rosa2)
        l.elipse(CX + sg * 12.5, 4, 2.6, 2.6, rosa, R=2)
    l.capsula(CX, 38, CX, 46, 4, 5, rosa2)
    l.elipse(CX, 27, 15, 14.5, rosa, R=11)
    l.pintar(l.m_elipse(CX - 5, 17, 6, 3), mez(rosa, (255, 255, 255), .25))
    for sg in (-1, 1):
        l.elipse(CX + sg * 7, 28, 5.6, 7.4, hexa('0e0a1c'), mat='cristal', R=4, sombra=False)
        l.elipse(CX + sg * 5.4, 25.5, 1.6, 2, hexa('f0f0ff'), sombra=False)
    l.linea([(CX - 3, 38), (CX + 3, 38)], hexa('7a2058'), 1)
    return l


def alien_ponele():
    l = Lienzo(49)
    rosa, rosa2 = hexa('e0509a'), hexa('b83a80')
    piel = hexa('d8a888')
    for sg in (-1, 1):
        l.capsula(CX + sg * 8, 80, CX + sg * 9, 112, 7.6, 6.4, rosa)
        l.elipse(CX + sg * 9.5, 118, 8.5, 4.6, rosa2, R=3)
        l.capsula(CX + sg * 20, 52, CX + sg * 26, 72, 6.8, 6, rosa)
        l.capsula(CX + sg * 26, 72, CX + sg * 28, 92, 6, 5.6, rosa)
        l.elipse(CX + sg * 28.5, 97, 6, 6, rosa2, R=4)          # manoplas
    for sg in (-1, 1): l.linea([(CX + sg * 9, 46), (CX + sg * 13, 78)], hexa('4a505c'), 2)     # correas de mochila
    l.poly([(CX - 19, 46), (CX + 19, 46), (CX + 21, 88), (CX - 21, 88)], rosa, R=12)
    l.linea([(CX, 54), (CX, 88)], hexa('c8ced8'), 1)
    l.rect(CX - 3, 72, CX + 3, 76, hexa('8a929e'), mat='metal', perfil='bisel', sombra=False)
    l.elipse(CX + 8, 76, 4.4, 4.4, hexa('7a7a86'), mat='tela', R=3, sombra=False)               # parche con X
    l.linea([(CX + 5.5, 73.5), (CX + 10.5, 78.5)], hexa('c0c0cc'), 2); l.linea([(CX + 10.5, 73.5), (CX + 5.5, 78.5)], hexa('c0c0cc'), 2)
    # capucha de alien con antenas y ojos
    for sg in (-1, 1):
        l.capsula(CX + sg * 8, 12, CX + sg * 15, 5, 1.2, 1, rosa2)
        l.elipse(CX + sg * 15.5, 4, 2.8, 2.8, rosa, R=2)
    l.elipse(CX, 27, 19, 22, rosa, R=12)
    for sg in (-1, 1):
        l.elipse(CX + sg * 10, 14, 6, 5.6, hexa('0e0a1c'), mat='cristal', R=4, sombra=False)
        l.elipse(CX + sg * 8.4, 12.2, 1.6, 1.6, hexa('f0f0ff'), sombra=False)
    l.elipse(CX, 29, 11.2, 13, rosa2, R=8, sombra=False)
    cabeza_humana(l, piel, cx=CX, cy=29, rx=9.8, ry=11.4, ojos=(60, 40, 30), sombra_ojos=False, mirada=None)
    l.poly([(CX - 10, 20), (CX - 6, 17), (CX + 6, 17), (CX + 10, 20), (CX + 8, 21), (CX - 8, 21)], mez(rosa2, (0, 0, 0), .15), R=3)
    return l


ORIGINALES = {
    # id de sprite: (función, [ids de carnet que salen de esta figura])
    'caballero': (caballero, ['caballero']),
    'vikingo': (vikingo, ['vikingo']),
    'viajero': (viajero, ['viajero']),
    'mago_clan_4': (mago_clan_4, ['mago_4']),
    'astronauta': (astronauta, ['astronauta']),
    'alien': (alien, ['alien']),
    'mago_clan_2': (mago_clan_2, ['mago_2']),
    'mago_clan_3': (mago_clan_3, ['mago_3']),
    'alien_ponele': (alien_ponele, ['alien_impostor']),   # el "impostor" del carnet es el chico disfrazado
    'viajero_pobre': (viajero_pobre, []),
}


def main():
    escribir = '--escribir' in sys.argv
    cuerpos, carnets = [], []
    for nombre, (fn, fotos) in ORIGINALES.items():
        l = fn()
        cuerpo = a_altura(l.imagen(CAJA_BUSTO), 380)
        cuerpos.append(cuerpo); carnets.append(a_altura(l.imagen(CAJA_CARNET), 170))
        if escribir: cuerpo.save(DESTINO / f'ing_{nombre}.webp', 'WEBP', quality=92, method=6)
        for f in fotos:
            if escribir: carnets[-1].save(DESTINO / f'foto_carnet_{f}.webp', 'WEBP', quality=92, method=6)
        print('listo:', nombre)
    # viajero2: el carnet del "falso" viajero (variante del mismo personaje con otra capa)
    c2 = a_altura(viajero2().imagen(CAJA_CARNET), 170)
    if escribir: c2.save(DESTINO / 'foto_carnet_viajero2.webp', 'WEBP', quality=92, method=6)
    guardar_hoja(cuerpos, carnets, '/tmp/claude-0/hoja_orig.png')


if __name__ == '__main__':
    main()

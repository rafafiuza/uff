from PPlay.gameimage import *
from PPlay.sprite import *
from PPlay.collision import *
from PPlay.window import *
from PPlay.keyboard import *
import menu
import random
import rankings

def cria_inimigo(matriz):
    for i in range(6):
        l = []
        for j in range(4):
            monstro = Sprite("Imagens/inimigo.png")
            monstro.set_position(i*monstro.width,j*monstro.height)
            l.append(monstro)
        matriz.append(l)

def move_inimigo(matriz, janela, movimentoInimigo):
    bateu = False
    for linhadeinimigos in matriz:
        for inimigo in linhadeinimigos:
                inimigo.x += movimentoInimigo* janela.delta_time()
                if (((inimigo.x >= (janela.width - inimigo.width - 5)) or (inimigo.x<-5))):
                           bateu = True
    if (bateu):
        movimentoInimigo *= -1
        for linhadeinimigos in matriz:
            for inimigo in linhadeinimigos:     
                inimigo.x += movimentoInimigo*janela.delta_time()
                inimigo.y += 30
    return movimentoInimigo

def desenha_inimigo(matriz):
    for linhadeinimigos in matriz:
        for inimigo in linhadeinimigos:
            inimigo.draw()

def colisao_inimigo(tiros, matriz, pontuacao):
    for linhadeinimigos in matriz:
        for j, inimigo in enumerate(linhadeinimigos):
            for i, tiro in enumerate(tiros):
                 if tiro.collided(inimigo):
                    tiros.pop(i)
                    linhadeinimigos.pop(j)
                    pontuacao += 50
    return pontuacao

def colisao_barreira(tiros, barreira):
    for i, tiro in enumerate(tiros):
        if tiro.collided(barreira):
            tiros.pop(i)

def vitoria():
    jan = Window(1200, 800)
    tela_vitoria = GameImage("Imagens/vitoriaa.png")
    tec =  Window.get_keyboard()
    while True:
        tela_vitoria.draw()
        if tec.key_pressed("ESC"):
            menu.menu()
        jan.update()

def derrota(pontuacao):
    jan = Window(1200, 800)
    tela_derrota = GameImage("Imagens/derrota.png")
    tec = Window.get_keyboard()
    nome = input("Digite seu nome: ")
    rankings.save(nome, pontuacao)
    while True:
        tela_derrota.draw()
        if tec.key_pressed("ESC"):
            menu.menu()
        jan.update()

def game_over(matriz, nav, pontuacao, jan):
    for linhadeinimigos in matriz:
        for inimigo in linhadeinimigos:
            if (inimigo.y+inimigo.height+5) >= jan.height - 115 - nav.height/2:
                derrota(pontuacao)


def cria_tiro_inimigo(matriz, listadetiroinimigo):
    for linhadeinimigos in matriz:
        for inimigo in linhadeinimigos:
            tiroinimigo = Sprite("Imagens/tiroinimigo.png", 1)
            tiroinimigo.x = inimigo.x + 50
            tiroinimigo.y = inimigo.y + tiroinimigo.height + 50
            if (random.random() < 0.1 and len(listadetiroinimigo) == 0):
                listadetiroinimigo.append(tiroinimigo)

def move_tiro_inimigo(jan, listadetiroinimigo, velocidadetiroinimigo):
        for i,tirinim in enumerate(listadetiroinimigo):
            tirinim.y += velocidadetiroinimigo*jan.delta_time()
            tirinim.draw()
            if (tirinim.y>jan.height):
                listadetiroinimigo.pop(i)


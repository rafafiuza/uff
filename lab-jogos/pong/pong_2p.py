from PPlay.window import *
from PPlay.gameimage import *
from PPlay.sprite import *
from PPlay.collision import *
import random


colisoes = 0
escolher = random.randint(0,1)

#imagens
janela = Window(800, 800)
janela.set_title("Spider-Pong (2 Jogadores)")
fundo = GameImage("fundo.jpeg")
bola = Sprite("bolinha.png", 1)
pad1 = Sprite("pad1.jpeg", 1)
pad2 = Sprite("pad2.jpg", 1)

#colocar a bolinha no meio
bola.set_position(janela.width/2 - bola.width/2, janela.height/2 - bola.height/2)

#velocidades
velocidadex = 300
velocidadey = 300
velocidadepad = 600

#posição dos pads
pad1.set_position(janela.width/90,(janela.height-pad1.height)/2)
pad2.set_position((janela.width-janela.width/90-pad2.width),(janela.height-pad1.height)/2)

teclado = Window.get_keyboard()
placaresquerda = 0
placardireita = 0

#extra
tempo = 0
tempo_velocidade = 10
segundos = 0
minutos = 0

while True:
    #velocidade com frame
    bola.x = bola.x + velocidadex * janela.delta_time()
    bola.y = bola.y + velocidadey * janela.delta_time()

    #contar os pontos
    if bola.x <= 5:
        placardireita += 1
        bola.set_position(janela.width/2 - bola.width/2, janela.height/2 - bola.height/2)
        velocidadex *= -1
        #extra
        velocidadex = 300
        velocidadey = 300
        segundos = 0
        minutos = 0
        tempo = 0
        count = 0
        pad1.height = 300
        pad2.height = 300

        #extra, ir para um lugar aleatorio quando contar ponto
        velocidadex = random.uniform(200, 400) * random.choice([-1, 1])
        velocidadey = random.uniform(200, 400) * random.choice([-1, 1])

    if bola.x >= (janela.width-bola.width - 5):
        placaresquerda += 1
        bola.set_position(janela.width/2 - bola.width/2, janela.height/2 - bola.height/2)
        velocidadex *= -1
        #extra
        velocidadex = 300
        velocidadey = 300
        segundos = 0
        minutos = 0
        tempo = 0
        count = 0
        pad1.height = 300
        pad2.height = 300

        #extra, ir para um lugar aleatorio ao contar ponto
        velocidadex = random.uniform(200, 400) * random.choice([-1, 1])
        velocidadey = random.uniform(200, 400) * random.choice([-1, 1])

    #colisão nas paredes superiores e inferiores
    if bola.y <= 0:
        velocidadey *= -1
        bola.y = 0
    if bola.y > (janela.height-bola.height):
        velocidadey *= -1
        bola.y = janela.height-bola.height

    #teclado
    if teclado.key_pressed("W") and pad1.y>0:
        pad1.move_y(-velocidadepad * janela.delta_time())
    if teclado.key_pressed("S") and pad1.y<(janela.height-pad1.height):
        pad1.move_y(velocidadepad * janela.delta_time())
    if teclado.key_pressed("UP") and pad2.y>0:
        pad2.move_y(-velocidadepad * janela.delta_time())
    if teclado.key_pressed("DOWN") and pad2.y<(janela.height-pad2.height):
        pad2.move_y(velocidadepad * janela.delta_time())

     #colisão   
    if (bola.collided(pad1)):
        bola.x += 1
        velocidadex *= -1
        colisoes += 1
    if (bola.collided(pad2)):
        bola.x -= 1
        velocidadex *= -1
        colisoes += 1
    
    #extra
    tempo += janela.delta_time()
    if tempo >= tempo_velocidade:
        velocidadex *= 2
        velocidadey *= 2
        tempo = 0
    
    segundos += janela.delta_time()
    if segundos >= 60:
        minutos += 1
        segundos -= 60

    # IA do Pad2
    '''if (bola.y > janela.height*(1/2) or bola.y>pad2.y) and velocidadex>0 and pad2.y<(janela.height-pad2.height):
        pad2.move_y(velocidadepad*janela.delta_time())
    if (bola.y < janela.height*(1/2) or bola.y<pad2.y) and velocidadex>0 and pad2.y>0:
        pad2.move_y(-velocidadepad*janela.delta_time())'''

    #draw de tudo
    fundo.draw()
    bola.draw()
    pad1.draw()
    pad2.draw()

    #placar
    janela.draw_text(str(placaresquerda), 30,4,60,(255,0,0))
    janela.draw_text(str(placardireita), janela.width-80,4,60,(255,0,0))
    #extra
    janela.draw_text("{:02d}:{:02d}".format(minutos, int(segundos)), janela.width / 2 - 40, 10, 40, (255, 0, 0), bold=True)
    #update
    janela.update()
    
import menu
import rankings
from PPlay.window import *
from PPlay.gameimage import *
from PPlay.sprite import *
from PPlay.keyboard import *
from PPlay.collision import *
from inimigos import *

def cria_tiro(nav, jan, tiros):
    tiro = Sprite("Imagens/tiro.png")
    tiro.set_position(nav.x+(nav.width/2)-2,jan.height-nav.height-tiro.height)
    tiros.append(tiro)
    return 0.7

def move_tiro(tiros, velocidadetiro, jan):
    for tiro in tiros:
        tiro.move_y(-velocidadetiro * jan.delta_time())
        tiro.draw()
        if tiro.y < 0:
            tiros.remove(tiro)

def move_jogador(tec, nav, jan, velocidade):
    if tec.key_pressed("A") or tec.key_pressed("LEFT"):
        nav.move_x(-velocidade * jan.delta_time())
        nav.x = nav.x - velocidade * jan.delta_time()
    if tec.key_pressed("D") or tec.key_pressed("RIGHT") :
        nav.move_x(velocidade * jan.delta_time())
        nav.x = nav.x + velocidade * jan.delta_time()
    if ((nav.x+nav.width/2)<0):
        nav.set_position(jan.width-nav.width/2, nav.y)
    if ((nav.x+nav.width/2)>jan.width):
        nav.set_position(0-nav.width/2,nav.y)

def calcula_fps(tempoInicial, frames, fps, clock, framerate):
    # Crio o deltaTime
    tempoAtual = time.time()
    deltaTime = tempoAtual - tempoInicial
    tempoInicial = tempoAtual
    # Gero o framerate a ser desenhado
    if frames==0:
        frames=300
        framerate = deltaTime  
    if frames>0:
        frames-=1
        # Conto o fps
    clock.tick(fps)
    return tempoInicial, frames, framerate


def play(velocidade, velocidadetiro, movimento_inimigo, velocidadetiroinimigo):

    jan = Window(1200, 800)
    jan.set_title("Space Invaders")

    nav = Sprite("Imagens/nave.png", 1)
    nav.set_position(jan.width/2 - nav.width/2, jan.height - 55 - nav.height/2)
    tec = Window.get_keyboard()
    tiros = []
    count = 0
    pontuacao = 0
    vtr = False
    fundo = GameImage("Imagens/fundo.png")
    vida = 10
    tiroinimigo = []
    matriz = []
    cria_inimigo(matriz)
    temporizador = 0
    colidiu = False

    barreira1semvida = False
    barreira2semvida = False
    barreira3semvida = False

    # Define o frame per second
    FPS = 60
    clock = pygame.time.Clock()
    # Defino o tempo inicial pro deltaTime
    tempoInicial = time.time()
    frames=0
    framerate = 0
    
    barreira1 = Sprite("Imagens/barreira.png", 1)
    barreira2 = Sprite("Imagens/barreira.png", 1)
    barreira3 = Sprite("Imagens/barreira.png", 1)
    vidabarreira1 = 3
    vidabarreira2 = 3
    vidabarreira3 = 3

    while True:

        fundo.draw()
        
        desenha_inimigo(matriz)

        tempoInicial, frames, framerate = calcula_fps(tempoInicial, frames, FPS, clock, framerate)

        vidaAntiga = vida

        movimento_inimigo = move_inimigo(matriz, jan, movimento_inimigo)
        game_over(matriz, nav, pontuacao, jan)
        
        move_jogador(tec, nav, jan, velocidade)

        if tec.key_pressed("SPACE") and count <= 0:
            count = cria_tiro(nav, jan, tiros)

        move_tiro(tiros, velocidadetiro, jan)
        if count > 0:
            count -= jan.delta_time()

        if len(tiros)>0:    
            pontuacao = colisao_inimigo(tiros, matriz, pontuacao)
        

        cria_tiro_inimigo(matriz, tiroinimigo)

        if len(tiroinimigo) != 0:
            move_tiro_inimigo(jan, tiroinimigo, velocidadetiroinimigo)

        if (colidiu == False):
            for tiro in tiroinimigo:
                if tiro.collided(nav) and (tiro in tiroinimigo):
                    tiroinimigo.remove(tiro)
                    nav.x = (jan.width - nav.width) / 2
                    vida -=1

        if (vidaAntiga != vida):
            colidiu = True

        if (colidiu):
            temporizador += 1
            if temporizador*jan.delta_time() <= 3:
                if temporizador % 2 == 0:
                    nav.draw()
            else:
                colidiu = False
        else:
            nav.draw()
            temporizador = 0

        if vida <= 0:
            derrota(pontuacao)
        
        for linhasdeinimigos in matriz:
            if len(linhasdeinimigos) == 0:
                vtr = True
            else:
                vtr = False
                break

        if vtr == True:
            if movimento_inimigo<0:
                movimento_inimigo *= -1
            movimento_inimigo += 25
            cria_inimigo(matriz)
            desenha_inimigo(matriz)
            vidabarreira1 = 3
            vidabarreira2 = 3
            vidabarreira3 = 3
            barreira1semvida = False
            barreira2semvida = False
            barreira3semvida = False
            barreira1.unhide()
            barreira2.unhide()
            barreira3.unhide()
            #vitoria()


        
        if tec.key_pressed("ESC"):
            menu.menu() 
        
        barreira1.set_position(240, jan.height - 115 - nav.height/2)
        barreira2.set_position(510, jan.height - 115 - nav.height/2)
        barreira3.set_position(780, jan.height - 115 - nav.height/2)
        

        if (barreira1semvida == False):
            barreira1.draw()
            for tiro in tiroinimigo:
                if tiro.collided(barreira1) and (tiro in tiroinimigo):
                    tiroinimigo.remove(tiro)
                    vidabarreira1 -=1

        if (barreira2semvida == False):
            barreira2.draw()
            for tiro in tiroinimigo:
                if tiro.collided(barreira2) and (tiro in tiroinimigo):
                    tiroinimigo.remove(tiro)
                    vidabarreira2 -=1

        if (barreira3semvida == False):
            barreira3.draw()
            for tiro in tiroinimigo:
                if tiro.collided(barreira3) and (tiro in tiroinimigo):
                    tiroinimigo.remove(tiro)
                    vidabarreira3 -=1

        if vidabarreira1 <=0:
            barreira1semvida = True
            barreira1.hide()
        if vidabarreira2 <= 0:
            barreira2semvida = True
            barreira2.hide()
        if vidabarreira3 <= 0:
            barreira3semvida = True
            barreira3.hide()

        colisao_barreira(tiros, barreira1)
        colisao_barreira(tiros, barreira2)
        colisao_barreira(tiros, barreira3)

 

        # Fps
        jan.draw_text(("FPS: "), 0, 50, size=24, font_name="Arial", bold=True,color=[255, 255, 255])
        jan.draw_text(str(int(framerate*10000)), 65, 50, size=24, font_name="Arial", bold=True,color=[255, 255, 255])

        jan.draw_text(("Pontuação: "), jan.width -160, 0, size=20, font_name="Arial", bold=True,color=[255, 255, 255])
        jan.draw_text(str(pontuacao), jan.width- 50, 0, size=20, font_name="Arial", bold=True,color=[255, 255, 255])
        jan.draw_text(("Vidas: "), jan.width - 1200, 0, size=20, font_name="Arial", bold=True,color=[255, 255, 255] )
        jan.draw_text((str(vida)), jan.width - 1140, 0, size=20, font_name="Arial", bold=True,color=[255, 255, 255])
        jan.update()
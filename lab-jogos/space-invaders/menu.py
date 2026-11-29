from PPlay.window import *
from PPlay.gameimage import *
from PPlay.sprite import *
from PPlay.keyboard import *
from PPlay.collision import *
from PPlay.mouse import *
import diff
import rankings
import jogar

def menu():
    jan = Window(1200, 800)
    jan.set_title("Bem vindo ao Space Invaders")
    play = Sprite("Imagens/botaoPlay.jpeg", 1)
    difi = Sprite("Imagens/botaoDif.jpeg", 1)
    rank = Sprite("Imagens/botaoRank.jpeg", 1)
    sair = Sprite("Imagens/botaoSair.jpeg", 1)

    tec = Window.get_keyboard()
    cursor = Mouse()
    play.set_position(510, 200)
    difi.set_position(510, 360)
    rank.set_position(510, 520)
    sair.set_position(510, 680)
    mouse = jan.get_mouse()

    while True:

        jan.set_background_color((0,0,0))
        
        if cursor.is_over_object(play) and cursor.is_button_pressed(1):
            jogar.play(400, 750, 100, 500)
        if cursor.is_over_object(difi) and cursor.is_button_pressed(1):
            diff.dificuldade()
        if cursor.is_over_object(rank) and cursor.is_button_pressed(1):
            rankings.rank()
        if cursor.is_over_object(sair) and cursor.is_button_pressed(1):
            jan.close()
        
        
        play.draw()
        difi.draw()
        rank.draw()
        sair.draw()
        jan.update()


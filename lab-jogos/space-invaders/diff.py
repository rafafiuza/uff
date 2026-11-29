from PPlay.sprite import *
from PPlay.window import *
from PPlay.keyboard import *
from PPlay.mouse import *
from time import sleep
import jogar
import menu

def dificuldade():
    jan = Window(1200, 800)
    jan.set_title("selecione a dificuldade:")
    
    ez = Sprite("Imagens/botaoEz.jpeg", 1)
    mid = Sprite("Imagens/botaoMed.jpeg", 1)
    hard = Sprite("Imagens/botaoHard.jpeg", 1)
    ez.set_position(240, 40)
    mid.set_position(510, 40)
    hard.set_position(780, 40)
    tec = Window.get_keyboard()
    cursor = Mouse()

    sleep(0.1)

    while True:
        jan.set_background_color((0,0,0))
        ez.draw()
        mid.draw()
        hard.draw()

        if cursor.is_over_object(ez) and cursor.is_button_pressed(1):
            jogar.play(400, 750, 100, 500)
        elif cursor.is_over_object(mid) and cursor.is_button_pressed(1):
            jogar.play(300, 500, 150, 500)
        elif cursor.is_over_object(hard) and cursor.is_button_pressed(1):
            jogar.play(200, 550, 175, 500)

        if tec.key_pressed("ESC"):
            menu.menu()

        jan.update()
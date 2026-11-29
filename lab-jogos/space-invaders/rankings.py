from PPlay.window import *
from PPlay.keyboard import *
from datetime import *
import menu

def save(nome, pontos):
    data = datetime.now()
    data2 = data.strftime("%d/%m/%Y")
    with open("pontuacao.txt", "a") as file:
        file.write(nome + " " + str(pontos) + " " + str(data2) + "\n")

def rank(): 
    jan = Window(1200, 800)
    tec = Window.get_keyboard()
    rows = []
    with open("pontuacao.txt", "r") as f:
        for elemento in f:
            temp = elemento.split("\n")
            for i in temp:
                rows.append(i)
    jan.set_background_color((0,0,0))
    i = 0
    rows.sort()
    rows.reverse()
    for row in rows:
        if (i<5):    
            jan.draw_text(row,jan.width/2 - 100,100+(40*i),color=(255,255,255), size=20, bold=True)
            i+=1
        else:
            break

    while True:
        #voltar quando apertar esc
        if tec.key_pressed("ESC"):
            menu.menu()
        jan.update()

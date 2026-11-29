# 🎮 Laboratório de Programação de Jogos

Jogos desenvolvidos em Python utilizando **Pygame** e a biblioteca **PPlay** (utilizada na disciplina na UFF).

## Pré-requisitos

- Python 3
- Pygame:

```bash
pip install pygame
```

> A biblioteca `PPlay` já está incluída dentro da pasta de cada jogo.

---

## 🕷️ Pong (`pong/`)

Pong com temática do Homem-Aranha, placar, cronômetro e aumento progressivo da velocidade da bola a cada 10 segundos.

### Como executar

```bash
cd pong

# Modo 1 jogador (contra a IA)
python pong_ia.py

# Modo 2 jogadores local
python pong_2p.py
```

### Controles

- **Jogador 1:** `W` (subir) / `S` (descer)
- **Jogador 2** *(em `pong_2p.py`)*: `↑` (subir) / `↓` (descer)

---

## 👾 Space Invaders (`space-invaders/`)

Clone de Space Invaders com menu inicial, 3 níveis de dificuldade, barreiras destrutíveis, sistema de vidas, ondas progressivas e tela de ranking.

### Como executar

```bash
cd space-invaders
python main.py
```

### Controles

- **Mover nave:** `A` / `D` ou `←` / `→`
- **Atirar:** `Espaço`
- **Voltar ao menu:** `ESC`

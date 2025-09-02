import pygame
import sys
import random
import os

# Inicializa o pygame
pygame.init()

# Define as dimensões da janela
largura = 640
altura = 480

# Cria a janela
tela = pygame.display.set_mode((largura, altura))

# Define o titulo da janela
pygame.display.set_caption('Jogo da Cobrinha Pygame')

# Define cores
cor_fundo = (0, 120, 120)  # cor azul esverdeado
cor_texto = (255, 255, 255)  # Branco
cor_selecionada = (255, 0, 0)  # Vermelho
cor_botao = (0, 0, 0)  # Preto
cor_botao_hover = (100, 100, 100)  # Cinza escuro

# Define a fonte
fonte = pygame.font.SysFont('times new roman', 36)

# Caminho do arquivo de recordes
caminho_recordes = "recordes.txt"

# Função para mostrar texto na tela
def mostrar_texto(texto, fonte, cor, superficie, x, y):
    textobj = fonte.render(texto, True, cor)
    textrect = textobj.get_rect()
    textrect.topleft = (x, y)
    superficie.blit(textobj, textrect)

# Função para desenhar um botão
def desenhar_botao(texto, x, y, largura, altura, cor_normal, cor_hover):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x + largura > mouse[0] > x and y + altura > mouse[1] > y:
        pygame.draw.rect(tela, cor_hover, (x, y, largura, altura))
        if click[0] == 1:
            return True
    else:
        pygame.draw.rect(tela, cor_normal, (x, y, largura, altura))
    mostrar_texto(texto, fonte, cor_texto, tela, x + (largura / 10), y + (altura / 10))
    return False

# Função para salvar os recordes
def salvar_recorde(pontuacao):
    try:
        with open(caminho_recordes, "a") as f:
            f.write(f"{pontuacao}\n")
    except Exception as e:
        print(f"Erro ao salvar o recorde: {e}")

# Função para carregar os recordes
def carregar_recordes():
    if not os.path.exists(caminho_recordes):
        return []
    try:
        with open(caminho_recordes, "r") as f:
            recordes = f.readlines()
        return [int(recorde.strip()) for recorde in recordes]
    except Exception as e:
        print(f"Erro ao carregar os recordes: {e}")
        return []

# Função para a tela de recordes
def tela_recordes():
    recordes = carregar_recordes()
    recordes.sort(reverse=True)
    while True:
        tela.fill(cor_fundo)
        mostrar_texto("Recordes", fonte, cor_texto, tela, 250, 50)
        y_offset = 100
        for recorde in recordes[:5]:  # Mostra os 5 maiores recordes
            mostrar_texto(f"{recorde}", fonte, cor_texto, tela, 250, y_offset)
            y_offset += 50
        voltar = desenhar_botao('Voltar', 250, 400, 140, 50, cor_botao, cor_botao_hover)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        if voltar:
            return
        
        pygame.display.update()

# Função para a tela de início
def tela_inicio():
    while True:
        tela.fill(cor_fundo)
        
        # Opções do menu
        jogar = desenhar_botao('Jogar', 250, 150, 140, 50, cor_botao, cor_botao_hover)
        recordes = desenhar_botao('Recordes', 250, 220, 140, 50, cor_botao, cor_botao_hover)
        sair = desenhar_botao('Sair', 250, 290, 140, 50, cor_botao, cor_botao_hover)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        if jogar:
            return 'jogar'
        if recordes:
            return 'recordes'
        if sair:
            pygame.quit()
            sys.exit()
        
        pygame.display.update()

# Função para exibir a pontuação
def mostra_pontuacao(escolha=1):
    fonte_pontuacao = pygame.font.SysFont('times new roman', 24)
    superficie_pontuacao = fonte_pontuacao.render('Pontuação : ' + str(len(cobra_corpo) - 3), True, (255, 255, 255))
    rect_pontuacao = superficie_pontuacao.get_rect()
    if escolha == 1:
        rect_pontuacao.midtop = (largura / 10, 15)
    else:
        rect_pontuacao.midtop = (largura / 2, altura / 1.25)
    tela.blit(superficie_pontuacao, rect_pontuacao)

# Função principal do jogo
def main():
    global cobra_pos, cobra_corpo, cor_cobra, cor_comida
    
    # Define a posição inicial da cobra
    cobra_pos = [100, 50]
    cobra_corpo = [[100, 50], [90, 50], [80, 50]]
    cor_cobra = (0, 255, 0)  # Cor da cobra
    cor_comida = (255, 0, 0)  # Cor da comida
    
    # Define as posições iniciais das comidas
    num_comidas = 5
    comidas_pos = [[random.randrange(1, (largura//10)) * 10,
                    random.randrange(1, (altura//10)) * 10] for _ in range(num_comidas)]
    comida_spawn = [True] * num_comidas

    # Define a direção inicial da cobra
    direcao = 'RIGHT'
    muda_para = direcao

    # Velocidade do jogo
    velocidade = 15
    clock = pygame.time.Clock()

    # Loop principal do jogo
    rodando = True
    while rodando:
        # Verifica todos os eventos do jogo
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    muda_para = 'UP'
                if evento.key == pygame.K_DOWN:
                    muda_para = 'DOWN'
                if evento.key == pygame.K_LEFT:
                    muda_para = 'LEFT'
                if evento.key == pygame.K_RIGHT:
                    muda_para = 'RIGHT'

        # Valida a direção
        if muda_para == 'UP' and direcao != 'DOWN':
            direcao = 'UP'
        if muda_para == 'DOWN' and direcao != 'UP':
            direcao = 'DOWN'
        if muda_para == 'LEFT' and direcao != 'RIGHT':
            direcao = 'LEFT'
        if muda_para == 'RIGHT' and direcao != 'LEFT':
            direcao = 'RIGHT'

        # Move a cobra
        if direcao == 'UP':
            cobra_pos[1] -= 10
        if direcao == 'DOWN':
            cobra_pos[1] += 10
        if direcao == 'LEFT':
            cobra_pos[0] -= 10
        if direcao == 'RIGHT':
            cobra_pos[0] += 10

        # Teleporta a cobra para o lado oposto ao atingir os limites da tela
        if cobra_pos[0] < 0:
            cobra_pos[0] = largura - 10
        if cobra_pos[0] >= largura:
            cobra_pos[0] = 0
        if cobra_pos[1] < 0:
            cobra_pos[1] = altura - 10
        if cobra_pos[1] >= altura:
            cobra_pos[1] = 0

        # Crescimento da cobra
        cobra_corpo.insert(0, list(cobra_pos))

        comida_comida = False
        for i, comida_pos in enumerate(comidas_pos):
            if cobra_pos[0] == comida_pos[0] and cobra_pos[1] == comida_pos[1]:
                comida_spawn[i] = False
                comida_comida = True

        if not comida_comida:
            cobra_corpo.pop()
        
        for i in range(num_comidas):
            if not comida_spawn[i]:
                comidas_pos[i] = [random.randrange(1, (largura//10)) * 10,
                                  random.randrange(1, (altura//10)) * 10]
                comida_spawn[i] = True

        # Preenche a tela com a cor de fundo
        tela.fill(cor_fundo)

        # Desenha a cobra
        for pos in cobra_corpo:
            pygame.draw.rect(tela, cor_cobra, pygame.Rect(pos[0], pos[1], 10, 10))

        # Desenha as comidas
        for comida_pos in comidas_pos:
            pygame.draw.rect(tela, cor_comida, pygame.Rect(comida_pos[0], comida_pos[1], 10, 10))

        # Verifica colisões com o próprio corpo
        for bloco in cobra_corpo[1:]:
            if cobra_pos[0] == bloco[0] and cobra_pos[1] == bloco[1]:
                rodando = False

        # Mostra a pontuação
        mostra_pontuacao()

        # Atualiza a tela
        pygame.display.update()

        # Controla a velocidade do jogo
        clock.tick(velocidade)

    # Salva a pontuação atual ao final do jogo
    salvar_recorde(len(cobra_corpo) - 3)

    # Finaliza o Pygame
    pygame.quit()
    sys.exit()

# Tela de início
while True:
    opcao = tela_inicio()
    if opcao == 'jogar':
        main()
    elif opcao == 'recordes':
        tela_recordes()
    elif opcao == 'sair':
        pygame.quit()
        sys.exit()

"""Gerador de vídeos sintéticos de raio (Semana 1, Projeto 1).

Você escreve o corpo de cada função. Os comentários dizem O QUE fazer,
não COMO. Faça uma função por sessão e teste antes de seguir.
"""
import cv2
import numpy as np


def criar_fundo(altura, largura, nivel=20, ruido=5, rng=None):
    """Retorna um frame uint8 (altura, largura) com fundo escuro e ruído gaussiano.

    Dica de estudo: o que acontece se você somar ruído em uint8 sem converter
    para float antes? Teste e veja (overflow).
    """
    # TODO: gerar ruído com rng.normal, somar ao nível, usar np.clip e converter para uint8

    noise = rng.normal(loc = 0.0, scale =ruido, size=(altura,largura))
    fundo = noise + nivel
    fundo = np.clip(fundo,0, 255 )
    fundo = fundo.astype(np.uint8)

    return fundo


def _caminhada(mascara, x, y, n_passos, passo_y, rng, espessura, vies, profundidade):
        altura, largura = mascara.shape

        for n in range(n_passos):
            dx =rng.integers(-3,4) + vies
            novo_x = np.clip(x + dx, 0, largura -1)
            novo_y = y + passo_y
            cv2.line(mascara, (int(round(x)), int(round(y))), (int(round(novo_x)), int(round(novo_y))), 255, espessura)
            x= novo_x
            y= novo_y
        
        return mascara


def desenhar_canal(altura, largura, rng, n_passos=200):
    """Retorna uma máscara binária (altura, largura) uint8 {0, 255} do canal.

    Ideia: caminhada aleatória de cima para baixo, com leve desvio lateral
    a cada passo. Ligue os pontos com cv2.line.
    """
    # TODO: ponto inicial no topo, loop de passos (dy fixo, dx aleatório), cv2.line na máscara
    mascara = np.zeros((altura, largura), dtype=np.uint8)
    passo_y = 0.95 * altura / n_passos
    _caminhada(mascara, largura // 2, 0, n_passos, passo_y, rng, 2, 0, 0)
    return mascara
   





def renderizar_frame(fundo, mascara, brilho):
    """Combina fundo + canal com um brilho (0 a 1). Retorna frame uint8.

    Dica: suavize a máscara com cv2.GaussianBlur para o canal não ficar serrilhado.
    """
    # TODO: borrar a máscara, escalar por brilho, somar ao fundo, clip e uint8
    raise NotImplementedError


def curva_de_brilho(n_frames):
    """Retorna um array (n_frames,) com o brilho por frame.

    Ideia: pulso rápido de subida, decaimento mais lento, mais flicker aleatório.
    """
    # TODO: definir o frame do pico, subida, decaimento exponencial, multiplicar por ruído
    raise NotImplementedError


def gerar_video(caminho, n_frames=60, tamanho=(256, 256), fps=30, semente=0):
    """Gera o vídeo e salva em `caminho`. Também salva a máscara verdadeira em .png."""
    rng = np.random.default_rng(semente)
    altura, largura = tamanho
    # TODO: mascara = desenhar_canal(...), brilhos = curva_de_brilho(...)
    # TODO: cv2.VideoWriter (codec 'mp4v'), loop nos frames: fundo novo a cada frame
    #       (ruído independente) + renderizar_frame, escrever, release no final
    # TODO: cv2.imwrite do caminho da máscara verdadeira (use para calcular Dice na Semana 2)
    raise NotImplementedError


if __name__ == "__main__":
    gerar_video("data/sintetico_00.mp4")

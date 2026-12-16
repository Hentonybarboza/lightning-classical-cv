import numpy as np
from src.gerador_sintetico import criar_fundo

rng = np.random.default_rng(0)
frame = criar_fundo(256,256, rng =rng)
print(frame.shape, frame.dtype, frame.min(), frame.max())

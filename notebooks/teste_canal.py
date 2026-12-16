import numpy as np
import matplotlib.pyplot as plt 
from src.gerador_sintetico import desenhar_canal

rng = np.random.default_rng(0)
mascara = desenhar_canal(256, 256, rng)
print(mascara.shape, mascara.dtype, mascara.max())
plt.imshow(mascara, cmap="gray")
plt.show()
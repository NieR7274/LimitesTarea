import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 1000)
y = np.sin(x) / x
y[x==0] = 1.0  # para graficar bien (discontinuidad removida visualmente)

plt.figure(figsize=(7,4))
plt.plot(x, y, label=r'$\sin x / x$')
plt.axhline(1, color='gray', linestyle='--', label='y=1')
plt.xlim(-10,10)
plt.ylim(-0.3,1.2)
plt.grid(True)
plt.legend()
plt.title(r'Gráfica de $\sin x / x$ (definida en 0 como 1 para visualización)')
plt.show()

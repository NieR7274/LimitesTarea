import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.0001, 5, 1000)
y = np.sin(x)/np.sqrt(x)

plt.plot(x, y, label=r'$\sin x / \sqrt{x}$')
plt.axhline(0, color='gray', linestyle='--')
plt.title(r'Gráfica de $f(x)=\sin x / \sqrt{x}$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()

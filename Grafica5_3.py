import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-0.5, 0.5, 1000)
x = x[x != 0]
y = np.sin(x)/x**2

plt.plot(x, y, label=r'$\sin x / x^2$')
plt.axhline(0, color='gray', linestyle='--')
plt.ylim(-50, 50)
plt.title(r'Gráfica de $f(x)=\sin x / x^2$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()

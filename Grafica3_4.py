import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-12, 12, 400)
y = x**2

# Casos
cases = [(25, 'Caso (a)'), (49, 'Caso (b)')]

plt.figure(figsize=(9, 5))

for i, (k, label) in enumerate(cases, 1):
    plt.subplot(1, 2, i)
    plt.plot(x, y, label=r'$y = x^2$', color='blue')
    plt.axhline(36, color='gray', linestyle=':')
    plt.axhline(36 + k, color='red', linestyle='--', label=fr'$y = 36 + {k}$')
    plt.axhline(36 - k, color='green', linestyle='--', label=fr'$y = 36 - {k}$')
    
    plt.title(f'{label}: |x² - 36| = {k}')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.ylim(-20, 100)
    plt.grid(True, linestyle=':')
    plt.legend()

plt.tight_layout()
plt.show()

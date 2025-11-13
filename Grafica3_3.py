import numpy as np
import matplotlib.pyplot as plt

# Valores de x
x = np.linspace(-12, 12, 400)
y = x**2

# Valores de k a graficar
k_values = [25, 49]

plt.figure(figsize=(8, 6))

# Graficamos la parábola y = x^2
plt.plot(x, y, label=r'$y = x^2$', color='blue')

# Graficamos las rectas horizontales para cada valor de k
for k in k_values:
    plt.axhline(36 + k, color='red', linestyle='--', label=fr'$y = 36 + {k}$')
    plt.axhline(36 - k, color='green', linestyle='--', label=fr'$y = 36 - {k}$')

# Sombreado de las regiones que cumplen |x^2 - 36| > k
# (fuera de las rectas)
for k in k_values:
    plt.fill_between(x, y, 36 + k, where=(y > 36 + k), color='orange', alpha=0.2)
    plt.fill_between(x, y, 36 - k, where=(y < 36 - k), color='orange', alpha=0.2)

# Personalización
plt.title(r'Gráfica de $|x^2 - 36| > k$ para $k = 25$ y $k = 49$')
plt.xlabel('x')
plt.ylabel('y')
plt.ylim(-20, 100)
plt.grid(True, linestyle=':')
plt.legend(loc='upper center', ncol=2)
plt.show()

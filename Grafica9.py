import numpy as np
import matplotlib.pyplot as plt
t = np.linspace(0, 1, 100)
v = 1 * (1 - np.exp(-9.8 * t))
plt.plot(t, v)
plt.title("v(t) = 1 - e^{-9.8t}")
plt.xlabel("t (s)")
plt.ylabel("v(t) (m/s)")
plt.grid()
plt.show()

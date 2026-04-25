import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(-5, 5, 200)
y = np.linspace(-5, 5, 200)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))
plt.imshow(Z, cmap='inferno', extent=[-5, 5, -5, 5])
plt.text(0, 0, "", color='white',
         ha='center', va='center', fontsize=20)
plt.axis('off')
plt.show()